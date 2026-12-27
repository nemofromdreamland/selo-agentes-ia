import asyncio

from apoio import ModeloFalso, fala
from test_executor import banco_sem_outro_processo, linhas  # noqa: F401

from selo.executor.__main__ import AMOSTRA, ler_casos, memoria_livre, mostrar_contagem, rodar_rodada


def test_amostra_roda_quatro_casos_e_mostra_tempo_e_memoria(tmp_path, capsys):
    casos = [c for c in ler_casos() if c["id"] in AMOSTRA]
    modelo = ModeloFalso([fala("R$ 2.400,00")], repetir=True)
    conversas = asyncio.run(
        rodar_rodada(tmp_path / "amostra", modelo, "falso:4b", casos, "abc", amostra=True)
    )
    mostrar_contagem(conversas, casos, amostra=True)
    assert [c["caso"] for c in linhas(tmp_path / "amostra")] == ["N1", "N3", "G1", "G6"]
    tela = capsys.readouterr().out
    assert tela.count("memória livre") == 4
    assert "75% na placa de vídeo" in tela
    assert "Tempo médio por conversa" in tela
    assert "60 conversas" in tela


def test_memoria_livre():
    assert memoria_livre() > 0
