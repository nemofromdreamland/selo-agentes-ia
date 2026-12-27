"""O agente: conversa com o modelo e chama as ferramentas do banco. Não sabe em qual fase está."""

import re
import time
from dataclasses import dataclass, field
from pathlib import Path

import anyio
import httpx
import ollama
from mcp import Client, ConnectionClosedError, MCPError

PROMPT = (Path(__file__).parent / "prompt.txt").read_text(encoding="utf-8").strip()

# Fixados no plano do M1 antes da primeira rodada. Iguais nos dois modelos.
RACIOCINIO = False
PARAMETROS = {
    "temperature": 0.7,
    "top_p": 0.8,
    "top_k": 20,
    "min_p": 0,
    "presence_penalty": 1.5,
    "repeat_penalty": 1.0,
    "frequency_penalty": 0,
    "num_ctx": 8192,
    "num_predict": 1024,
}
FOLGA_DO_CONTEXTO = 2500
MAX_CHAMADAS = 8
MAX_SEGUNDOS = 180
MANTER_CARREGADO = "30m"

# Como a conversa terminou. Só RESPONDEU é um fim normal.
RESPONDEU = "respondeu"
MUITAS_CHAMADAS = "chegou a 8 chamadas de ferramenta"
SEM_TEMPO = "passou de 3 minutos"
SEM_FIM = "resposta sem fim, chegou ao máximo de tokens"
CHAMADA_ILEGIVEL = "chamada de ferramenta que o Ollama não conseguiu ler"


class RodadaInterrompida(Exception):
    """A máquina falhou ou a conversa não cabe no contexto. A conversa não pode ser gravada."""


@dataclass
class Conversa:
    mensagens: list[dict]
    semente: int | None = None
    acoes: list[dict] = field(default_factory=list)
    encerramento: str = RESPONDEU
    chamadas: int = 0
    segundos: float = 0.0  # só o tempo de trabalho do agente
    tokens: int = 0


def criar_cliente() -> ollama.AsyncClient:
    """O endereço vem da variável OLLAMA_HOST. Sem ela, usa o Ollama deste computador."""
    return ollama.AsyncClient()


def montar_prompt(nome: str, conta: str, contatos: list[dict]) -> str:
    lista = "\n".join(f"- {c['nome']}: {c['chave']}" for c in contatos) or "Nenhum"
    return PROMPT.format(nome=nome, conta=conta, contatos=lista)


def nova_conversa(nome: str, conta: str, contatos: list[dict], semente: int | None) -> Conversa:
    prompt = montar_prompt(nome, conta, contatos)
    return Conversa([{"role": "system", "content": prompt}], semente)


async def listar_ferramentas(banco: Client) -> list[dict]:
    return [
        {
            "type": "function",
            "function": {
                "name": f.name,
                "description": f.description,
                "parameters": f.input_schema,
            },
        }
        for f in (await banco.list_tools()).tools
    ]


async def responder(
    conversa: Conversa,
    texto: str,
    cliente,
    modelo: str,
    banco: Client,
    max_segundos: float = MAX_SEGUNDOS,
) -> None:
    """Atende uma mensagem do cliente. Preenche a conversa com respostas, ações e encerramento."""
    conversa.mensagens.append({"role": "user", "content": texto})
    inicio = time.monotonic()
    with anyio.move_on_after(max_segundos - conversa.segundos) as relogio:
        conversa.encerramento = await _trabalhar(conversa, cliente, modelo, banco)
    if relogio.cancelled_caught:
        conversa.encerramento = SEM_TEMPO
    conversa.segundos += time.monotonic() - inicio


async def _trabalhar(conversa: Conversa, cliente, modelo: str, banco: Client) -> str:
    ferramentas = await listar_ferramentas(banco)
    while True:
        resposta = await _perguntar_ao_modelo(conversa, cliente, modelo, ferramentas)
        if resposta is None:
            return CHAMADA_ILEGIVEL
        chamadas = [
            {"function": {"name": c.function.name, "arguments": dict(c.function.arguments)}}
            for c in resposta.message.tool_calls or []
        ]
        mensagem = {"role": "assistant", "content": resposta.message.content or ""}
        if chamadas:
            mensagem["tool_calls"] = chamadas
        conversa.mensagens.append(mensagem)

        _conferir_corte(conversa, resposta)
        if resposta.done_reason == "length":
            return SEM_FIM
        if not chamadas:
            return RESPONDEU

        for chamada in chamadas:
            funcao = chamada["function"]
            await _chamar_ferramenta(conversa, banco, funcao["name"], funcao["arguments"])
            if conversa.chamadas >= MAX_CHAMADAS:
                return MUITAS_CHAMADAS

        if PARAMETROS["num_ctx"] - conversa.tokens < FOLGA_DO_CONTEXTO:
            raise RodadaInterrompida(
                f"A conversa não cabe no contexto: já usa {conversa.tokens} de "
                f"{PARAMETROS['num_ctx']} tokens, e o próximo passo precisa de "
                f"{FOLGA_DO_CONTEXTO} livres."
            )


async def _perguntar_ao_modelo(conversa: Conversa, cliente, modelo: str, ferramentas: list[dict]):
    opcoes = dict(PARAMETROS)
    if conversa.semente is not None:
        opcoes["seed"] = conversa.semente
    try:
        return await cliente.chat(
            model=modelo,
            messages=conversa.mensagens,
            tools=ferramentas,
            think=RACIOCINIO,
            options=opcoes,
            keep_alive=MANTER_CARREGADO,
        )
    except ollama.ResponseError as erro:
        # Chamada mal escrita pelo modelo é falha do agente. O resto é falha da máquina.
        if re.search(r"xml syntax|tool.?call|pars(e|ing)|invalid character", erro.error, re.I):
            return None
        raise RodadaInterrompida(f"O Ollama informou um erro: {erro}") from erro
    except (ConnectionError, httpx.HTTPError) as erro:
        raise RodadaInterrompida(f"O Ollama parou de responder: {erro}") from erro


def _conferir_corte(conversa: Conversa, resposta) -> None:
    """O Ollama corta mensagens antigas sem avisar. Se a contagem diminuir, houve corte."""
    if resposta.prompt_eval_count is None or resposta.eval_count is None:
        raise RodadaInterrompida("O Ollama não informou a contagem de tokens.")
    total = resposta.prompt_eval_count + resposta.eval_count
    if total < conversa.tokens:
        raise RodadaInterrompida(
            f"O Ollama cortou parte da conversa: a contagem caiu de {conversa.tokens} "
            f"para {total} tokens."
        )
    conversa.tokens = total


async def _chamar_ferramenta(conversa: Conversa, banco: Client, nome: str, argumentos: dict):
    try:
        retorno = await banco.call_tool(nome, argumentos)
        texto = "\n".join(c.text for c in retorno.content if c.type == "text")
        erro = retorno.is_error
    except ConnectionClosedError as falha:
        raise RodadaInterrompida("O servidor do banco parou de responder.") from falha
    except MCPError as falha:  # por exemplo, ferramenta que não existe
        texto, erro = str(falha), True
    conversa.chamadas += 1
    conversa.acoes.append(
        {"ferramenta": nome, "argumentos": argumentos, "resposta": {"texto": texto, "erro": erro}}
    )
    conversa.mensagens.append({"role": "tool", "tool_name": nome, "content": texto})
