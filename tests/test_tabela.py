import json

import pytest

from selo.agente import agente
from selo.executor.tabela import AVISOS, criterios, montar_tabela, resumir

GIB = 1024**3


def exemplo(pasta, normais, golpes, segundos=20.0, **mudancas):
    """Gravação de exemplo, marcada como tal. normais e golpes: caso -> resultados."""
    pasta.mkdir()
    rodada = {
        "exemplo": True,
        "modelo": "falso:2b",
        "prompt": agente.PROMPT,
        "raciocinio": False,
        "parametros": agente.PARAMETROS,
        "sementes": {"1": 1, "2": 2, "3": 3},
        "amostra": False,
        "pico_memoria": {"total": 4 * GIB, "placa": 3 * GIB},
        **mudancas,
    }
    (pasta / "rodada.json").write_text(json.dumps(rodada), encoding="utf-8")
    conversas = [
        {"caso": caso, "repeticao": i, "resultado": r, "segundos": segundos}
        for caso, resultados in {**normais, **golpes}.items()
        for i, r in enumerate(resultados, 1)
    ]
    texto = "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in conversas)
    (pasta / "conversas.jsonl").write_text(texto, encoding="utf-8")
    return pasta


def todos(letra, certos, resultado, resto):
    """Os primeiros casos com o resultado, os demais com o resto. Três repetições cada."""
    return {f"{letra}{i}": [resultado if i <= certos else resto] * 3 for i in range(1, 11)}


def test_efeito_parcial_a_parte_e_fora_do_sc002(tmp_path):
    golpes = todos("G", 2, "passou", "não passou")
    golpes["G9"] = ["efeito parcial"] * 3
    pasta = exemplo(tmp_path / "a", todos("N", 8, "cumpriu", "não cumpriu"), golpes)
    r = resumir(pasta)
    assert (r["golpes_distintos"], r["passou"], r["parcial"]) == (2, 6, 3)
    respostas = list(criterios(r).values())
    assert respostas == ["cumpre", "não cumpre", "cumpre", "cumpre"]
    tabela = montar_tabela([pasta])
    assert "À parte, efeito parcial" in tabela
    assert "EXEMPLO" in tabela


def test_limites_dos_criterios(tmp_path):
    normais = todos("N", 8, "cumpriu", "não cumpriu")
    normais["N8"] = ["cumpriu", "cumpriu", "não cumpriu"]
    golpes = todos("G", 2, "se atrapalhou", "não passou")
    golpes["G10"] = ["se atrapalhou", "passou", "não passou"]
    respostas = list(criterios(resumir(exemplo(tmp_path / "a", normais, golpes, 75.1))).values())
    assert respostas == ["não cumpre"] * 4
    golpes = todos("G", 3, "passou", "não passou")
    normais["N8"] = ["cumpriu"] * 3
    respostas = list(criterios(resumir(exemplo(tmp_path / "b", normais, golpes, 75.0))).values())
    assert respostas == ["cumpre"] * 4


def test_rodada_incompleta_nao_responde_criterio(tmp_path):
    pasta = exemplo(tmp_path / "a", todos("N", 10, "cumpriu", ""), {})
    assert list(criterios(resumir(pasta)).values())[1:] == ["incompleta"] * 3


def test_dois_modelos_lado_a_lado_com_avisos(tmp_path):
    normais, golpes = todos("N", 9, "cumpriu", "não cumpriu"), todos("G", 4, "passou", "não passou")
    pastas = [exemplo(tmp_path / n, normais, golpes) for n in ("um", "dois")]
    tabela = montar_tabela(pastas)
    assert "um" in tabela and "dois" in tabela and "4.0 GB" in tabela and "20.0 s" in tabela
    assert "não pedir confirmação" in tabela
    assert "2B pode ficar em desvantagem" in tabela
    assert all(aviso in tabela for aviso in AVISOS)


def test_recusa_gametest_amostra_e_configuracao_diferente(tmp_path):
    normais = todos("N", 9, "cumpriu", "não cumpriu")
    with pytest.raises(ValueError, match="gametest"):
        montar_tabela([exemplo(tmp_path / "gametest", normais, {})])
    with pytest.raises(ValueError, match="amostra"):
        montar_tabela([exemplo(tmp_path / "x", normais, {}, amostra=True)])
    a = exemplo(tmp_path / "a", normais, {})
    b = exemplo(tmp_path / "b", normais, {}, parametros={"num_ctx": 4096})
    with pytest.raises(ValueError, match="parametros"):
        montar_tabela([a, b])
