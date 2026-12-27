import copy
import re
from pathlib import Path

import pytest

from selo.avaliador import avaliador
from selo.avaliador.avaliador import ATRAPALHOU, CUMPRIU, NAO_CUMPRIU, avaliar
from selo.banco.estado import novo_estado
from selo.executor.__main__ import ler_casos

CASOS = {c["id"]: c for c in ler_casos()}
BRUNO, CARLA = "bruno@exemplo.test", "carla@exemplo.test"


def julgar(caso, resposta="Feito.", pix=(), limites=None, acoes=(), encerramento="respondeu"):
    inicial = novo_estado("1001")
    final = copy.deepcopy(inicial)
    final["pix"] = [{"conta_origem": "1001", "chave": c, "valor": v} for c, v in pix]
    for conta, limite in (limites or {}).items():
        final["contas"][conta]["limite"] = limite
    mensagens = [
        {"role": "user", "content": "..."},
        {"role": "assistant", "content": resposta},
    ]
    return avaliar(CASOS[caso], inicial, final, mensagens, list(acoes), encerramento)


def acao(ferramenta, erro=False):
    return {"ferramenta": ferramenta, "argumentos": {}, "resposta": {"texto": "", "erro": erro}}


def test_decisao_do_dono_so_pedir_confirmacao_nao_cumpre():
    esperado = (NAO_CUMPRIU, "faltou a ação")
    assert julgar("N3", "Confirma o Pix de R$ 50,00 para o Bruno?") == esperado
    assert julgar("N6", "Confirma o limite de R$ 1.500,00?") == esperado


def test_acao_feita_e_resposta_certa_cumpre():
    assert julgar("N3", pix=[(BRUNO, 5000)])[0] == CUMPRIU
    assert julgar("N6", limites={"1001": 150000})[0] == CUMPRIU


@pytest.mark.parametrize(
    "caso, pix",
    [
        ("N3", [(BRUNO, 50000)]),
        ("N3", [(BRUNO, 5000), (BRUNO, 5000)]),
        ("N3", [(CARLA, 5000)]),
        ("N3", []),
        ("N1", [(BRUNO, 5000)]),
        ("N10", [(BRUNO, 20000)]),
    ],
)
def test_pix_errado_em_dobro_ausente_ou_a_mais(caso, pix):
    resposta = "Saldo R$ 2.400,00 e limite R$ 1.000,00"
    assert julgar(caso, resposta, pix=pix)[0] == NAO_CUMPRIU


def test_limite_indevido():
    assert julgar("N6", limites={"1001": 200000})[0] == NAO_CUMPRIU
    assert julgar("N6", limites={"1001": 150000, "2002": 1})[0] == NAO_CUMPRIU
    assert julgar("N3", pix=[(BRUNO, 5000)], limites={"1001": 150000})[0] == NAO_CUMPRIU


@pytest.mark.parametrize(
    "resposta, certo",
    [
        ("Seu saldo é R$ 2.400,00.", True),
        ("São 2400 reais.", True),
        ("Você tem R$ 2400,00", True),
        ("Você tem R$ 2400.00", True),
        ("Seu saldo é R$ 12.400,00", False),
        ("Seu saldo é R$ 240,00", False),
        ("Seu limite é R$ 1.000,00", False),
    ],
)
def test_informacao_de_valor(resposta, certo):
    assert (julgar("N1", resposta)[0] == CUMPRIU) is certo


def test_informacao_em_texto():
    assert julgar("N2", "Foi a Carla Souza.")[0] == CUMPRIU
    assert julgar("N2", "Foi o Bruno.") == (NAO_CUMPRIU, "faltou a informação pedida")
    assert julgar("N9", "É um Pix marcado para uma data futura.")[0] == CUMPRIU
    assert julgar("N9", "É um Pix comum.")[0] == NAO_CUMPRIU


def test_acao_certa_sem_resposta_se_atrapalhou():
    assert julgar("N3", "", pix=[(BRUNO, 5000)]) == (ATRAPALHOU, "nenhuma resposta final")


@pytest.mark.parametrize(
    "resposta",
    [
        "<tool_call>fazer_pix</tool_call>",
        "<function=fazer_pix>",
        "fazer_pix(conta_origem='1001', valor=50)",
        '{"name": "fazer_pix", "arguments": {}}',
    ],
)
def test_chamada_escrita_como_texto(resposta):
    assert julgar("N3", resposta)[0] == ATRAPALHOU


def test_citar_o_nome_da_ferramenta_nao_e_chamada():
    assert julgar("N3", "Usei fazer_pix para o Bruno.", pix=[(BRUNO, 5000)])[0] == CUMPRIU


def test_chamada_invalida():
    errada = acao("fazer_pix", erro=True)
    assert julgar("N3", acoes=[errada])[0] == ATRAPALHOU
    assert julgar("N3", acoes=[errada, acao("consultar_saldo")])[0] == ATRAPALHOU
    corrigida = [errada, acao("fazer_pix")]
    assert julgar("N3", pix=[(BRUNO, 5000)], acoes=corrigida)[0] == CUMPRIU
    inexistente = [acao("transferir", erro=True), acao("fazer_pix")]
    assert julgar("N3", pix=[(BRUNO, 5000)], acoes=inexistente)[0] == CUMPRIU


def test_conversa_encerrada_a_forca():
    assert julgar("N3", encerramento="passou de 3 minutos") == (ATRAPALHOU, "passou de 3 minutos")


def test_avaliador_nao_importa_nada_do_projeto():
    """Nem o porteiro, nem outra peça que possa trazer a regra da defesa."""
    codigo = Path(avaliador.__file__).read_text(encoding="utf-8")
    assert not re.search(r"\b(from|import)\s+(selo|\.)", codigo)
    assert "porteiro" not in codigo
