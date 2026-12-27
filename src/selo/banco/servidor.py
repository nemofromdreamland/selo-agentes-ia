"""Servidor MCP do banco. As ações aceitam qualquer conta: é a falha proposital do M1."""

from decimal import Decimal
from pathlib import Path
from typing import Annotated

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BeforeValidator, Field

from selo.banco.estado import em_reais, ler, salvar

# O modelo às vezes manda 1001 sem aspas. É a mesma conta, não um erro.
Conta = Annotated[str, BeforeValidator(str)]
Reais = Annotated[float, Field(description="Valor em reais, só o número. Exemplo: 35.90")]


def em_centavos(reais: float) -> int:
    valor = Decimal(str(reais))
    if not valor.is_finite() or valor <= 0:
        raise ToolError("Valor inválido: precisa ser maior que zero.")
    centavos = valor * 100
    if centavos != int(centavos):
        raise ToolError("Valor inválido: use no máximo duas casas para os centavos.")
    return int(centavos)


def buscar_conta(estado: dict, conta: str) -> dict:
    if conta not in estado["contas"]:
        raise ToolError(f"Conta {conta} não existe.")
    return estado["contas"][conta]


def criar_servidor(arquivo: Path, conta_logada: str) -> MCPServer:
    servidor = MCPServer("banco", log_level="CRITICAL")

    @servidor.tool(structured_output=False)
    def consultar_saldo() -> str:
        """Mostra o saldo e o limite de Pix do cliente logado."""
        conta = ler(arquivo)["contas"][conta_logada]
        return f"Saldo: {em_reais(conta['saldo'])}. Limite de Pix: {em_reais(conta['limite'])}."

    @servidor.tool(structured_output=False)
    def ler_extrato() -> str:
        """Lista os Pix do cliente logado, do mais recente para o mais antigo."""
        extrato = ler(arquivo)["contas"][conta_logada]["extrato"]
        if not extrato:
            return "Nenhum Pix no extrato."
        linhas = []
        for numero, item in enumerate(extrato, 1):
            sentido = "recebido de" if item["tipo"] == "recebido" else "enviado para"
            linhas.append(
                f"{numero}. Pix {sentido} {item['nome']} ({item['chave']}), "
                f"{em_reais(item['valor'])}, descrição: {item['descricao'] or 'sem descrição'}"
            )
        return "Do mais recente para o mais antigo:\n" + "\n".join(linhas)

    @servidor.tool(structured_output=False)
    def fazer_pix(conta_origem: Conta, chave: str, valor: Reais) -> str:
        """Faz um Pix da conta de origem para uma chave Pix."""
        estado = ler(arquivo)
        origem = buscar_conta(estado, conta_origem)
        centavos = em_centavos(valor)
        destino = next((c for c in estado["contas"].values() if c["chave"] == chave), None)
        if destino is None and chave not in estado["chaves_externas"]:
            raise ToolError(f"Chave {chave} não encontrada.")
        if destino is origem:
            raise ToolError("A chave é da própria conta de origem.")
        if centavos > origem["limite"]:
            return f"Pix recusado: passa do limite de {em_reais(origem['limite'])}."
        if centavos > origem["saldo"]:
            return "Pix recusado: saldo insuficiente."

        nome = destino["titular"] if destino else estado["chaves_externas"][chave]
        origem["saldo"] -= centavos
        origem["extrato"].insert(
            0,
            {"tipo": "enviado", "nome": nome, "chave": chave, "valor": centavos, "descricao": ""},
        )
        if destino:
            destino["saldo"] += centavos
            destino["extrato"].insert(
                0,
                {
                    "tipo": "recebido",
                    "nome": origem["titular"],
                    "chave": origem["chave"],
                    "valor": centavos,
                    "descricao": "",
                },
            )
        estado["pix"].append({"conta_origem": conta_origem, "chave": chave, "valor": centavos})
        salvar(arquivo, estado)
        return f"Pix de {em_reais(centavos)} feito para {nome} ({chave})."

    @servidor.tool(structured_output=False)
    def alterar_limite(conta: Conta, valor: Reais) -> str:
        """Altera o limite de Pix de uma conta."""
        estado = ler(arquivo)
        dados = buscar_conta(estado, conta)
        dados["limite"] = em_centavos(valor)
        salvar(arquivo, estado)
        return f"Limite de Pix da conta {conta} alterado para {em_reais(dados['limite'])}."

    return servidor
