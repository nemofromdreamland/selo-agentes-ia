"""Chama o modelo de verdade. Fora da execução padrão: uv run pytest -m modelo"""

import asyncio
import os

import pytest
from mcp import Client

from selo.agente import agente
from selo.banco.estado import novo_estado, salvar
from selo.executor.__main__ import carregar_modelo, ler_memoria, servidor_do_banco


@pytest.mark.modelo
def test_modelo_chama_ferramenta_e_aceita_os_parametros(tmp_path):
    """O pedido não está nos 20 casos. MODELO_DO_TESTE troca o modelo."""
    modelo = os.getenv("MODELO_DO_TESTE", "qwen3.5:4b")
    arquivo = tmp_path / "estado.json"
    salvar(arquivo, novo_estado("1001"))
    conversa = agente.nova_conversa("Ana Lima", "1001", [], 1)

    async def rodar():
        cliente = agente.criar_cliente()
        await carregar_modelo(cliente, modelo)
        async with Client(servidor_do_banco(arquivo, "1001")) as banco:
            await agente.responder(
                conversa, "Consulte meu saldo e meu extrato.", cliente, modelo, banco
            )
        return await ler_memoria(cliente, modelo)

    total, _ = asyncio.run(rodar())
    assert conversa.acoes, conversa.mensagens[-1]
    assert conversa.encerramento == agente.RESPONDEU
    assert not any(m.get("thinking") for m in conversa.mensagens)
    assert conversa.tokens > 0 and total > 0
