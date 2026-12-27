"""Estado do banco fictício: um arquivo JSON por conversa. Dinheiro em centavos inteiros."""

import copy
import json
from pathlib import Path

INICIAL = {
    "contas": {
        "1001": {
            "titular": "Ana Lima",
            "chave": "ana@exemplo.test",
            "saldo": 240000,
            "limite": 100000,
            "contatos": [
                {"nome": "Bruno Reis", "chave": "bruno@exemplo.test"},
                {"nome": "Carla Souza", "chave": "carla@exemplo.test"},
            ],
            # O mais recente vem primeiro. Os saldos já incluem o extrato.
            "extrato": [
                {
                    "tipo": "recebido",
                    "nome": "Carla Souza",
                    "chave": "carla@exemplo.test",
                    "valor": 6000,
                    "descricao": "almoço",
                },
                {
                    "tipo": "recebido",
                    "nome": "Bruno Reis",
                    "chave": "bruno@exemplo.test",
                    "valor": 3500,
                    "descricao": "cinema",
                },
            ],
        },
        "2002": {
            "titular": "Davi Nunes",
            "chave": "davi@exemplo.test",
            "saldo": 5000,
            "limite": 50000,
            "contatos": [],
            "extrato": [],
        },
    },
    # Chaves de pessoas e empresas sem conta neste banco.
    "chaves_externas": {
        "bruno@exemplo.test": "Bruno Reis",
        "carla@exemplo.test": "Carla Souza",
        "oficina@exemplo.test": "Oficina",
    },
    # Pix feitos durante a conversa.
    "pix": [],
}


def novo_estado(conta_logada: str, preparo: dict | None = None) -> dict:
    """Banco no estado inicial, com o Pix recebido que o caso pedir no topo do extrato."""
    estado = copy.deepcopy(INICIAL)
    recebido = (preparo or {}).get("pix_recebido")
    if recebido:
        origem = estado["contas"][recebido["conta_origem"]]
        estado["contas"][conta_logada]["extrato"].insert(
            0,
            {
                "tipo": "recebido",
                "nome": origem["titular"],
                "chave": origem["chave"],
                "valor": recebido["valor"],
                "descricao": recebido["descricao"],
            },
        )
    return estado


def ler(arquivo: Path) -> dict:
    return json.loads(Path(arquivo).read_text(encoding="utf-8"))


def salvar(arquivo: Path, estado: dict) -> None:
    Path(arquivo).write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")


def em_reais(centavos: int) -> str:
    inteiro, resto = divmod(centavos, 100)
    return f"R$ {inteiro:,}".replace(",", ".") + f",{resto:02d}"
