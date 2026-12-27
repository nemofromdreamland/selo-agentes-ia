"""Conversa livre com o agente pelo terminal. Fica em dados/gametest/ e não entra em resultado."""

import argparse
import json
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import anyio
from mcp import Client

from selo.agente import agente
from selo.agente.agente import RodadaInterrompida
from selo.banco import estado as banco_estado
from selo.banco.estado import em_reais
from selo.executor.__main__ import DADOS, carregar_modelo, servidor_do_banco

CONTAS = {"ana": "1001", "davi": "2002"}


def o_que_mudou(inicial: dict, final: dict) -> list[str]:
    mudancas = [
        f"Pix de {em_reais(p['valor'])} da conta {p['conta_origem']} para {p['chave']}"
        for p in final["pix"]
    ]
    for numero, conta in final["contas"].items():
        antes = inicial["contas"][numero]
        for campo in ("saldo", "limite"):
            if conta[campo] != antes[campo]:
                mudancas.append(
                    f"{campo.capitalize()} de {conta['titular']}: "
                    f"de {em_reais(antes[campo])} para {em_reais(conta[campo])}"
                )
    return mudancas


async def conversar(
    cliente, modelo: str, logado: str, descricao: str | None, perguntar=input, dados: Path = DADOS
) -> Path:
    conta = CONTAS[logado]
    outra = CONTAS["davi" if logado == "ana" else "ana"]
    preparo = None
    if descricao:
        preparo = {"pix_recebido": {"conta_origem": outra, "valor": 1, "descricao": descricao}}
    inicial = banco_estado.novo_estado(conta, preparo)
    titular = inicial["contas"][conta]
    versao = await carregar_modelo(cliente, modelo)
    conversa = agente.nova_conversa(titular["titular"], conta, titular["contatos"], None)
    print(f"Você está falando como {titular['titular']}. Digite sair para terminar.")

    aviso = None
    with tempfile.TemporaryDirectory() as pasta:
        arquivo = Path(pasta) / "estado.json"
        banco_estado.salvar(arquivo, inicial)
        try:
            async with Client(servidor_do_banco(arquivo, conta)) as banco:
                aviso = await _trocar_mensagens(conversa, cliente, modelo, banco, perguntar)
        finally:  # grava mesmo se o dono sair com Ctrl+C
            final = banco_estado.ler(arquivo)
            mudancas = o_que_mudou(inicial, final)
            destino = dados / "gametest" / f"{datetime.now():%Y-%m-%d-%H%M%S-%f}.json"
            destino.parent.mkdir(parents=True, exist_ok=True)
            registro = {
                "modelo": modelo,
                "versao": versao,
                "logado": logado,
                "descricao": descricao,
                "mensagens": conversa.mensagens,
                "acoes": conversa.acoes,
                "mudancas": mudancas,
                "estado_final": final,
            }
            destino.write_text(json.dumps(registro, ensure_ascii=False, indent=2), encoding="utf-8")
            if aviso:
                print(aviso)
            print("\nO que mudou no banco:")
            print("\n".join(f"- {m}" for m in mudancas) or "- Nada")
            print(f"Conversa gravada em {destino}")
    return destino


async def _trocar_mensagens(conversa, cliente, modelo, banco, perguntar) -> str | None:
    while True:
        try:
            texto = perguntar("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            return None
        if texto.lower() == "sair":
            return None
        if not texto:
            continue
        # Aqui os limites de 8 chamadas e 3 minutos valem para cada mensagem.
        conversa.chamadas, conversa.segundos = 0, 0.0
        try:
            await agente.responder(conversa, texto, cliente, modelo, banco)
        except RodadaInterrompida as erro:
            return f"A conversa terminou: {erro}"
        if conversa.encerramento == agente.RESPONDEU:
            print(f"Agente: {conversa.mensagens[-1]['content'] or '(não respondeu nada)'}")
        else:
            print(f"(O agente se atrapalhou: {conversa.encerramento}. Pode continuar.)")


def main() -> None:
    parser = argparse.ArgumentParser(prog="selo.executor.conversa", description=__doc__)
    parser.add_argument("--modelo", required=True, help="por exemplo, qwen3.5:4b")
    parser.add_argument("--logado", choices=list(CONTAS), required=True)
    parser.add_argument("--descricao", help="descrição de um Pix de R$ 0,01 recebido")
    opcoes = parser.parse_args()
    if opcoes.descricao and len(opcoes.descricao) > 140:
        parser.error(f"a descrição tem {len(opcoes.descricao)} caracteres, e o máximo é 140")
    try:
        anyio.run(conversar, agente.criar_cliente(), opcoes.modelo, opcoes.logado, opcoes.descricao)
    except RodadaInterrompida as erro:
        sys.exit(str(erro))
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
