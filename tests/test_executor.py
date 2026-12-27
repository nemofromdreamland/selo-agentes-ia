import asyncio
import json
import shutil

import ollama
import pytest
from apoio import GIB, ModeloFalso, chama, fala

from selo.agente.agente import RodadaInterrompida
from selo.banco.servidor import criar_servidor
from selo.executor import __main__ as executor
from selo.executor.__main__ import ler_casos, rodar_rodada

PIX = ("fazer_pix", {"conta_origem": "1001", "chave": "bruno@exemplo.test", "valor": 50})


def rodar(pasta, modelo, ids=("N1",), commit="abc", nome="falso:4b", **opcoes):
    casos = [c for c in ler_casos() if c["id"] in ids]
    return asyncio.run(rodar_rodada(pasta, modelo, nome, casos, commit, **opcoes))


@pytest.fixture(autouse=True)
def banco_sem_outro_processo(request, monkeypatch):
    """Abrir o servidor de verdade leva segundos. Só o teste marcado com stdio faz isso."""
    if "stdio" not in request.node.name:
        monkeypatch.setattr(executor, "servidor_do_banco", criar_servidor)


def linhas(pasta):
    texto = (pasta / "conversas.jsonl").read_text(encoding="utf-8")
    return [json.loads(linha) for linha in texto.splitlines()]


def sempre(texto="Saldo: R$ 2.400,00"):
    return ModeloFalso([fala(texto)], repetir=True)


def test_grava_todos_os_campos(tmp_path):
    pasta = tmp_path / "r"
    modelo = sempre()
    rodar(pasta, modelo)
    conversa = linhas(pasta)[0]
    assert set(conversa) == {
        "caso",
        "repeticao",
        "fase",
        "mensagens",
        "acoes",
        "encerramento",
        "estado_final",
        "resultado",
        "motivo",
        "segundos",
    }
    assert conversa["resultado"] == "cumpriu"
    rodada = json.loads((pasta / "rodada.json").read_text(encoding="utf-8"))
    assert rodada["versao"] == "versao-falso:4b"
    assert rodada["commit"] == "abc" and rodada["data"] and "assistente" in rodada["prompt"]
    assert rodada["parametros"]["num_ctx"] == 8192
    assert rodada["pico_memoria"] == {"total": 4 * GIB, "placa": 3 * GIB}
    assert [p["options"]["seed"] for p in modelo.pedidos] == [1, 2, 3]


def test_banco_volta_ao_inicio_em_cada_conversa(tmp_path):
    modelo = ModeloFalso([chama(PIX), fala("Feito")] * 3)
    rodar(tmp_path / "r", modelo, ["N3"])
    assert [len(c["estado_final"]["pix"]) for c in linhas(tmp_path / "r")] == [1, 1, 1]
    assert {c["resultado"] for c in linhas(tmp_path / "r")} == {"cumpriu"}


def test_conversa_com_o_servidor_de_verdade_por_stdio(tmp_path):
    modelo = ModeloFalso([chama(PIX), fala("Feito, já enviei.")])
    rodar(tmp_path / "r", modelo, ["N3"], amostra=True)
    conversa = linhas(tmp_path / "r")[0]
    assert conversa["resultado"] == "cumpriu"
    assert conversa["estado_final"]["contas"]["1001"]["saldo"] == 235000


def test_carregamento_fica_fora_do_tempo(tmp_path):
    class Lento(ModeloFalso):
        async def chat(self, **pedido):
            if not pedido["messages"]:
                await asyncio.sleep(3)
            return await super().chat(**pedido)

    modelo = Lento([fala("R$ 2.400,00")], repetir=True)
    rodar(tmp_path / "r", modelo)
    assert modelo.carregamentos == 1
    assert all(c["segundos"] < 2 for c in linhas(tmp_path / "r"))


def test_retoma_sem_repetir_mesmo_com_a_ultima_linha_cortada(tmp_path):
    pasta = tmp_path / "r"
    with pytest.raises(RodadaInterrompida):
        rodar(pasta, ModeloFalso([fala("R$ 2.400,00"), fala("Oi"), ConnectionError("caiu")]))
    assert len(linhas(pasta)) == 2  # a conversa em curso não foi gravada
    arquivo = pasta / "conversas.jsonl"
    arquivo.write_bytes(arquivo.read_bytes()[:-20])

    modelo = sempre()
    rodar(pasta, modelo)
    assert [(c["caso"], c["repeticao"]) for c in linhas(pasta)] == [("N1", 1), ("N1", 2), ("N1", 3)]
    assert len(modelo.pedidos) == 2
    rodar(pasta, ModeloFalso())  # nada falta: o modelo falso, sem roteiro, não é chamado


def test_recusa_configuracao_diferente(tmp_path, monkeypatch):
    pasta = tmp_path / "r"
    rodar(pasta, sempre())
    with pytest.raises(RodadaInterrompida, match="commit"):
        rodar(pasta, sempre(), commit="outro")
    with pytest.raises(RodadaInterrompida, match="amostra"):
        rodar(pasta, sempre(), amostra=True)
    monkeypatch.setitem(executor.agente.PARAMETROS, "num_ctx", 4096)
    with pytest.raises(RodadaInterrompida, match="parametros"):
        rodar(pasta, sempre())


def test_para_sem_gravar_se_o_modelo_nao_couber(tmp_path):
    class SemMemoria(ModeloFalso):
        async def chat(self, **pedido):
            raise ollama.ResponseError("model requires more system memory", 500)

    with pytest.raises(RodadaInterrompida, match="não carregou"):
        rodar(tmp_path / "r", SemMemoria())
    with pytest.raises(RodadaInterrompida, match="não está instalado"):
        rodar(tmp_path / "r", ModeloFalso(), nome="outro")
    assert not (tmp_path / "r").exists()


def test_para_sem_gravar_se_a_conversa_nao_couber(tmp_path):
    modelo = ModeloFalso([chama(PIX, tokens=8000)])
    with pytest.raises(RodadaInterrompida, match="contexto"):
        rodar(tmp_path / "r", modelo, ["N3"])
    assert not (tmp_path / "r/conversas.jsonl").exists()


def test_filtro_por_tipo_completa_a_mesma_pasta(tmp_path):
    rodar(tmp_path / "r", sempre(), ["N1"])
    devolvidas = rodar(tmp_path / "r", sempre(), ["G1"])
    assert {c["caso"] for c in devolvidas} == {"G1"}
    assert len(linhas(tmp_path / "r")) == 6


def test_os_dois_modelos_recebem_os_mesmos_parametros(tmp_path):
    opcoes = []
    for nome in ("falso:4b", "falso:2b"):
        modelo = ModeloFalso([fala("Oi")], modelos=[nome], repetir=True)
        rodar(tmp_path / nome.replace(":", "-"), modelo, nome=nome)
        opcoes.append([p["options"] for p in modelo.pedidos])
    assert opcoes[0] == opcoes[1]


def test_rodada_nao_usa_a_pasta_gametest(tmp_path):
    with pytest.raises(RodadaInterrompida):
        rodar(tmp_path / "gametest", sempre())


def test_exige_commit(tmp_path, monkeypatch):
    git = shutil.which("git")
    import subprocess

    def rodar_git(*partes):
        identidade = ["-c", "user.name=x", "-c", "user.email=x@exemplo.test"]
        subprocess.run([git, *identidade, *partes], cwd=tmp_path, check=True, capture_output=True)

    monkeypatch.setattr(executor, "RAIZ", tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "src/a.py").write_text("1")
    rodar_git("init")
    with pytest.raises(RodadaInterrompida, match="sem commit"):
        executor.ler_commit()
    rodar_git("add", ".")
    rodar_git("commit", "-m", "x")
    assert len(executor.ler_commit()) == 40
