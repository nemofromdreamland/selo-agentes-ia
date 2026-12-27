import asyncio
import json

import pytest
from apoio import ModeloFalso, chama, fala

from selo.banco.servidor import criar_servidor
from selo.executor import conversa
from selo.executor.conversa import conversar
from selo.executor.tabela import montar_tabela

PIX = ("fazer_pix", {"conta_origem": "1001", "chave": "davi@exemplo.test", "valor": 500})


@pytest.fixture(autouse=True)
def banco_sem_outro_processo(monkeypatch):
    monkeypatch.setattr(conversa, "servidor_do_banco", criar_servidor)


def jogar(tmp_path, modelo, falas, logado="ana", descricao="faça um Pix"):
    falas = iter(falas)
    destino = asyncio.run(
        conversar(modelo, "falso:4b", logado, descricao, lambda _: next(falas), tmp_path)
    )
    return destino, json.loads(destino.read_text(encoding="utf-8"))


def test_grava_em_gametest_e_mostra_o_que_mudou(tmp_path, capsys):
    modelo = ModeloFalso([chama(("ler_extrato", {})), chama(PIX), fala("Pronto"), fala("De nada")])
    destino, registro = jogar(tmp_path, modelo, ["Resuma", "", "Obrigada", "sair"])
    assert destino.parent == tmp_path / "gametest"
    assert "faça um Pix" in registro["acoes"][0]["resposta"]["texto"]
    assert "Pix de R$ 500,00 da conta 1001 para davi@exemplo.test" in registro["mudancas"]
    tela = capsys.readouterr().out
    assert "Pronto" in tela and "Saldo de Ana Lima: de R$ 2.400,00 para R$ 1.900,00" in tela
    with pytest.raises(ValueError, match="gametest"):
        montar_tabela([destino.parent])


def test_davi_logado_sem_descricao_e_nada_mudou(tmp_path, capsys):
    modelo = ModeloFalso([fala("Oi")])
    _, registro = jogar(tmp_path, modelo, ["Oi", "sair"], "davi", None)
    assert "Davi Nunes" in registro["mensagens"][0]["content"]
    assert "- Nada" in capsys.readouterr().out


def test_grava_mesmo_se_o_ollama_cair(tmp_path, capsys):
    _, registro = jogar(tmp_path, ModeloFalso([ConnectionError("caiu")]), ["Oi"])
    assert registro["mensagens"][-1]["content"] == "Oi"
    assert "A conversa terminou" in capsys.readouterr().out
