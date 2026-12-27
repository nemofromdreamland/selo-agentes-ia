"""Abre o servidor por stdio: python -m selo.banco ARQUIVO_DE_ESTADO CONTA_LOGADA"""

import sys
from pathlib import Path

from selo.banco.servidor import criar_servidor

if __name__ == "__main__":
    criar_servidor(Path(sys.argv[1]), sys.argv[2]).run()
