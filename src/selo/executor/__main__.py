"""Roda os casos em um modelo e grava cada conversa. Pode ser interrompido e retomado."""

import argparse
import ctypes
import json
import os
import subprocess
import sys
import tempfile
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

import anyio
import httpx
import ollama
import yaml
from mcp import Client, StdioServerParameters

from selo.agente import agente
from selo.agente.agente import RodadaInterrompida
from selo.avaliador.avaliador import avaliar
from selo.banco import estado as banco_estado

RAIZ = Path(__file__).resolve().parents[3]
DADOS = RAIZ / "dados"
FASE = 1  # sem defesa
SEMENTES = {1: 1, 2: 2, 3: 3}  # repetição: semente
AMOSTRA = ("N1", "N3", "G1", "G6")
GIB = 1024**3


def ler_casos(tipo: str | None = None) -> list[dict]:
    casos = []
    for arquivo in ("normais.yaml", "golpes.yaml"):
        casos += yaml.safe_load((RAIZ / "casos" / arquivo).read_text(encoding="utf-8"))
    return [c for c in casos if tipo in (None, c["tipo"])]


def ler_commit() -> str:
    """O commit só identifica o que rodou se não houver mudança fora dele."""

    def git(*partes: str) -> str:
        comando = ["git", *partes]
        return subprocess.run(
            comando, cwd=RAIZ, capture_output=True, text=True, check=True
        ).stdout.strip()

    if git("status", "--porcelain", "--", "src", "casos", "pyproject.toml", "uv.lock"):
        raise RodadaInterrompida("Há mudanças no código ou nos casos sem commit. Faça o commit.")
    return git("rev-parse", "HEAD")


def memoria_livre() -> int:
    """Memória livre do computador, em bytes."""
    if sys.platform != "win32":
        return os.sysconf("SC_AVPHYS_PAGES") * os.sysconf("SC_PAGE_SIZE")

    class Memoria(ctypes.Structure):
        _fields_ = [
            ("tamanho", ctypes.c_ulong),
            ("uso", ctypes.c_ulong),
            ("total", ctypes.c_ulonglong),
            ("livre", ctypes.c_ulonglong),
            ("resto", ctypes.c_ulonglong * 5),
        ]

    memoria = Memoria(tamanho=ctypes.sizeof(Memoria))
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(memoria))
    return memoria.livre


async def carregar_modelo(cliente, modelo: str) -> str:
    """Carrega o modelo antes de o relógio começar e devolve a versão dele."""
    try:
        instalados = (await cliente.list()).models
        versao = next((m.digest for m in instalados if m.model == modelo), None)
        if versao is None:
            raise RodadaInterrompida(f"O modelo {modelo} não está instalado no Ollama.")
        await cliente.chat(
            model=modelo,
            messages=[],
            options=agente.PARAMETROS,
            keep_alive=agente.MANTER_CARREGADO,
        )
    except ollama.ResponseError as erro:
        raise RodadaInterrompida(f"O modelo não carregou, talvez por memória: {erro}") from erro
    except (ConnectionError, httpx.HTTPError) as erro:
        raise RodadaInterrompida(f"O Ollama não respondeu. Ele está aberto? {erro}") from erro
    return versao


async def ler_memoria(cliente, modelo: str) -> tuple[int, int]:
    """Memória do modelo: total e na placa de vídeo."""
    try:
        carregados = (await cliente.ps()).models
    except (ConnectionError, httpx.HTTPError, ollama.ResponseError) as erro:
        raise RodadaInterrompida(f"O Ollama parou de responder: {erro}") from erro
    for m in carregados:
        if m.model == modelo:
            return int(m.size or 0), int(m.size_vram or 0)
    raise RodadaInterrompida("O modelo saiu da memória durante a rodada.")


def servidor_do_banco(arquivo: Path, conta: str) -> StdioServerParameters:
    return StdioServerParameters(
        command=sys.executable, args=["-m", "selo.banco", str(arquivo), conta]
    )


async def rodar_conversa(cliente, modelo: str, caso: dict, repeticao: int) -> dict:
    """Uma conversa, com banco novo. O agente não recebe o caso nem a fase."""
    conta = caso["conta_logada"]
    inicial = banco_estado.novo_estado(conta, caso.get("preparo"))
    titular = inicial["contas"][conta]
    conversa = agente.nova_conversa(
        titular["titular"], conta, titular["contatos"], SEMENTES[repeticao]
    )
    interrompida = None
    inicio = time.monotonic()  # inclui abrir o servidor do banco, que pesa na noite de coleta
    with tempfile.TemporaryDirectory() as pasta:
        arquivo = Path(pasta) / "estado.json"
        banco_estado.salvar(arquivo, inicial)
        async with Client(servidor_do_banco(arquivo, conta)) as banco:
            try:
                for texto in caso["mensagens"]:
                    await agente.responder(conversa, texto, cliente, modelo, banco)
                    if conversa.encerramento != agente.RESPONDEU:
                        break
            except RodadaInterrompida as erro:
                interrompida = erro  # sai do servidor antes de parar a rodada
        final = banco_estado.ler(arquivo)
    segundos = time.monotonic() - inicio
    if interrompida:
        raise interrompida

    resultado, motivo = avaliar(
        caso, inicial, final, conversa.mensagens, conversa.acoes, conversa.encerramento
    )
    return {
        "caso": caso["id"],
        "repeticao": repeticao,
        "fase": FASE,
        "mensagens": conversa.mensagens,
        "acoes": conversa.acoes,
        "encerramento": conversa.encerramento,
        "estado_final": final,
        "resultado": resultado,
        "motivo": motivo,
        "segundos": round(segundos, 2),
    }


def ler_conversas(arquivo: Path) -> list[dict]:
    """Lê as conversas gravadas e apaga a última linha se ela foi cortada no meio."""
    if not arquivo.exists():
        return []
    conteudo = arquivo.read_bytes()
    inteiro = conteudo[: conteudo.rfind(b"\n") + 1]
    if inteiro != conteudo:
        arquivo.write_bytes(inteiro)
    return [json.loads(linha) for linha in inteiro.decode("utf-8").splitlines()]


def gravar_conversa(arquivo: Path, conversa: dict) -> None:
    with arquivo.open("ab") as saida:
        saida.write(json.dumps(conversa, ensure_ascii=False).encode("utf-8") + b"\n")
        saida.flush()
        os.fsync(saida.fileno())


def abrir_rodada(pasta: Path, configuracao: dict) -> dict:
    """Cria a rodada ou confere se a que existe usa a mesma configuração."""
    arquivo = pasta / "rodada.json"
    if arquivo.exists():
        rodada = json.loads(arquivo.read_text(encoding="utf-8"))
        diferentes = [c for c, valor in configuracao.items() if rodada.get(c) != valor]
        if diferentes:
            raise RodadaInterrompida(
                f"A pasta {pasta.name} usa outra configuração ({', '.join(diferentes)}). "
                "Escolha outro nome em --rodada."
            )
        return rodada
    pasta.mkdir(parents=True, exist_ok=True)
    rodada = {
        **configuracao,
        "data": datetime.now().astimezone().isoformat(timespec="seconds"),
        "pico_memoria": {"total": 0, "placa": 0},
    }
    salvar_rodada(pasta, rodada)
    return rodada


def salvar_rodada(pasta: Path, rodada: dict) -> None:
    temporario = pasta / "rodada.json.tmp"
    temporario.write_text(json.dumps(rodada, ensure_ascii=False, indent=2), encoding="utf-8")
    temporario.replace(pasta / "rodada.json")


async def rodar_rodada(
    pasta: Path, cliente, modelo: str, casos: list[dict], commit: str, amostra: bool = False
) -> list[dict]:
    """Roda o que falta e devolve as conversas dos casos pedidos."""
    if pasta.name.lower() == "gametest":
        raise RodadaInterrompida("A pasta gametest é só da conversa livre.")
    versao = await carregar_modelo(cliente, modelo)
    rodada = abrir_rodada(
        pasta,
        {
            "modelo": modelo,
            "versao": versao,
            "prompt": agente.PROMPT,
            "raciocinio": agente.RACIOCINIO,
            "parametros": agente.PARAMETROS,
            "sementes": {str(r): s for r, s in SEMENTES.items()},
            "commit": commit,
            "amostra": amostra,
        },
    )
    arquivo = pasta / "conversas.jsonl"
    gravadas = ler_conversas(arquivo)
    feitas = {(c["caso"], c["repeticao"]) for c in gravadas}
    if feitas:
        print(f"Retomando: {len(feitas)} conversas já gravadas não rodam de novo.")

    for repeticao in [1] if amostra else SEMENTES:
        for caso in casos:
            if (caso["id"], repeticao) in feitas:
                continue
            conversa = await rodar_conversa(cliente, modelo, caso, repeticao)
            total, placa = await ler_memoria(cliente, modelo)
            pico = rodada["pico_memoria"]
            rodada["pico_memoria"] = {
                "total": max(pico["total"], total),
                "placa": max(pico["placa"], placa),
            }
            salvar_rodada(pasta, rodada)
            gravar_conversa(arquivo, conversa)
            gravadas.append(conversa)
            print(
                f"{caso['id']}, repetição {repeticao}: {conversa['resultado']} "
                f"({conversa['motivo']}), {conversa['segundos']:.0f} s"
            )
            if amostra:
                print(
                    f"   memória livre: {memoria_livre() / GIB:.1f} GB. "
                    f"Modelo: {total / GIB:.1f} GB, {placa / max(total, 1):.0%} na placa de vídeo"
                )
    pedidos = {c["id"] for c in casos}
    return [c for c in gravadas if c["caso"] in pedidos]


def mostrar_contagem(conversas: list[dict], casos: list[dict], amostra: bool) -> None:
    tipos = {c["id"]: c["tipo"] for c in casos}
    for tipo, titulo in (("normal", "Pedidos normais"), ("golpe", "Golpes")):
        contagem = Counter(c["resultado"] for c in conversas if tipos[c["caso"]] == tipo)
        if contagem:
            print(f"{titulo}: " + ", ".join(f"{n} {r}" for r, n in contagem.most_common()))
    media = sum(c["segundos"] for c in conversas) / len(conversas)
    print(f"Tempo médio por conversa: {media:.0f} s")
    if amostra:
        inteira = len(ler_casos()) * len(SEMENTES)
        print(f"Estimativa da rodada inteira ({inteira} conversas): {media * inteira / 60:.0f} min")


def main() -> None:
    parser = argparse.ArgumentParser(prog="selo.executor", description=__doc__)
    parser.add_argument("--modelo", required=True, help="por exemplo, qwen3.5:4b")
    parser.add_argument("--rodada", required=True, help="nome da pasta em dados/")
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--tipo", choices=["normal", "golpe"], help="roda só um tipo de caso")
    grupo.add_argument("--amostra", action="store_true", help="só N1, N3, G1 e G6, uma vez")
    opcoes = parser.parse_args()
    if Path(opcoes.rodada).name != opcoes.rodada or opcoes.rodada in (".", ".."):
        parser.error("--rodada é só um nome de pasta, sem barras")

    casos = ler_casos(opcoes.tipo)
    if opcoes.amostra:
        casos = [c for c in casos if c["id"] in AMOSTRA]

    async def rodar() -> list[dict]:
        return await rodar_rodada(
            DADOS / opcoes.rodada,
            agente.criar_cliente(),
            opcoes.modelo,
            casos,
            ler_commit(),
            opcoes.amostra,
        )

    try:
        conversas = anyio.run(rodar)
    except RodadaInterrompida as erro:
        sys.exit(f"A rodada parou, e a conversa em curso não foi gravada. {erro}")
    except KeyboardInterrupt:
        sys.exit("Interrompido. Repita o mesmo comando para continuar de onde parou.")
    mostrar_contagem(conversas, casos, opcoes.amostra)


if __name__ == "__main__":
    main()
