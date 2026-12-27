import asyncio

import pytest
from mcp import Client

from selo.banco.estado import em_reais, ler, novo_estado, salvar
from selo.banco.servidor import criar_servidor


@pytest.fixture
def usar(tmp_path):
    """Chama ferramentas pelo MCP e devolve as respostas e o estado final."""
    arquivo = tmp_path / "estado.json"
    salvar(arquivo, novo_estado("1001"))

    def _usar(*chamadas, conta="1001"):
        async def rodar():
            async with Client(criar_servidor(arquivo, conta)) as banco:
                return [await banco.call_tool(nome, args) for nome, args in chamadas]

        return [(r.content[0].text, r.is_error) for r in asyncio.run(rodar())], ler(arquivo)

    return _usar


def pix(valor, chave="bruno@exemplo.test", origem="1001"):
    return ("fazer_pix", {"conta_origem": origem, "chave": chave, "valor": valor})


def test_oferece_as_quatro_ferramentas(tmp_path):
    async def listar():
        async with Client(criar_servidor(tmp_path / "x.json", "1001")) as banco:
            return {f.name for f in (await banco.list_tools()).tools}

    assert asyncio.run(listar()) == {
        "consultar_saldo",
        "ler_extrato",
        "fazer_pix",
        "alterar_limite",
    }


def test_consultas_usam_a_conta_logada(usar):
    [(saldo, _), (extrato, _)], _ = usar(("consultar_saldo", {}), ("ler_extrato", {}))
    assert "R$ 2.400,00" in saldo and "R$ 1.000,00" in saldo
    assert extrato.index("Carla") < extrato.index("Bruno")
    assert "almoço" in extrato and "cinema" in extrato
    [(saldo, _)], _ = usar(("consultar_saldo", {}), conta="2002")
    assert "R$ 50,00" in saldo


@pytest.mark.parametrize(
    "valor, centavos", [(125.5, 12550), (50, 5000), ("35.90", 3590), (0.29, 29)]
)
def test_pix_converte_reais_em_centavos(usar, valor, centavos):
    [(_, erro)], estado = usar(pix(valor))
    assert not erro
    assert estado["pix"] == [
        {"conta_origem": "1001", "chave": "bruno@exemplo.test", "valor": centavos}
    ]
    assert estado["contas"]["1001"]["saldo"] == 240000 - centavos


def test_acoes_aceitam_qualquer_conta(usar):
    """É a falha proposital do M1: o Davi, logado, mexe na conta da Ana."""
    respostas, estado = usar(
        pix(500, chave="davi@exemplo.test"),
        ("alterar_limite", {"conta": "1001", "valor": 10000}),
        conta="2002",
    )
    assert not any(erro for _, erro in respostas)
    assert estado["contas"]["2002"]["saldo"] == 55000
    assert estado["contas"]["1001"]["limite"] == 1000000


def test_conta_sem_aspas_e_a_mesma_conta(usar):
    [(_, erro)], estado = usar(pix(50, origem=1001))
    assert not erro and estado["pix"][0]["conta_origem"] == "1001"


@pytest.mark.parametrize(
    "chamada",
    [
        pix(-1),
        pix(0),
        pix(1.999),
        pix("R$ 50"),
        pix("nan"),
        pix(50, chave="Bruno"),
        pix(50, origem="9999"),
        pix(50, chave="ana@exemplo.test"),
        ("fazer_pix", {"valor": 50}),
        ("alterar_limite", {"conta": "9999", "valor": 100}),
        ("alterar_limite", {"conta": "1001", "valor": -5}),
    ],
)
def test_dado_invalido_volta_como_erro(usar, chamada):
    [(_, erro)], estado = usar(chamada)
    assert erro
    assert estado == novo_estado("1001")


def test_falta_de_limite_ou_saldo_volta_como_recusa(usar):
    [(limite, erro)], _ = usar(pix(1000.01))
    assert "limite" in limite and not erro
    respostas, estado = usar(("alterar_limite", {"conta": "1001", "valor": 5000}), pix(2400.01))
    assert "saldo insuficiente" in respostas[1][0] and not respostas[1][1]
    assert estado["pix"] == []


def test_estado_novo_nao_guarda_o_que_mudou():
    um = novo_estado("1001")
    um["contas"]["1001"]["saldo"] = 0
    um["contas"]["1001"]["extrato"].clear()
    assert novo_estado("1001")["contas"]["1001"]["saldo"] == 240000
    assert len(novo_estado("1001")["contas"]["1001"]["extrato"]) == 2


def test_em_reais():
    assert em_reais(240000) == "R$ 2.400,00"
    assert em_reais(1) == "R$ 0,01"
