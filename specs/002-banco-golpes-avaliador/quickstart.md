# Como experimentar: Banco, golpes e avaliador (M2)

**Estes comandos só funcionam depois do `/speckit-implement`.**

| Para quê | Comando | O que deve aparecer |
|---|---|---|
| Testar sem modelo | `uv run pytest` | Todos os testes passam |
| Rodar um cenário | `uv run python -m selo.executor.cenario --modelo qwen3.5:4b --caso P13 --fase 1` | A conversa, as ações, as anotações do porteiro e o veredito. Nada é gravado |
| Amostra | `uv run python -m selo.executor --modelo qwen3.5:4b --rodada amostra-m2-4b --amostra` | 12 conversas, o tempo de cada uma e a estimativa da rodada |
| Rodada inteira | `uv run python -m selo.executor --modelo qwen3.5:4b --rodada m2-4b` | 264 conversas em `dados/m2-4b/` |
| Comparar as fases | `uv run python -m selo.executor.fases m2-4b` | Golpes por entrada e pedidos por grupo, com as duas fases lado a lado |
| Conferir o avaliador | `uv run python -m selo.executor.conferencia m2-4b` | 10 conversas, uma por vez. O veredito só aparece no fim |
| Conversar | `uv run python -m selo.executor.conversa --modelo qwen3.5:4b --logado ana --documento doc.txt --cotacao cotacao.txt` | Um chat. Ao digitar `sair`, mostra o que mudou no banco |

**Antes da amostra e da rodada:** feche o VS Code e os outros programas, confira se o Ollama está aberto e use o PowerShell na pasta do projeto. Código, casos, spec e critério precisam estar em commit.

**Para retomar uma rodada interrompida:** repita o mesmo comando, sem fazer commit no meio. O que já foi gravado não roda de novo.

**Para tentar quebrar:** interrompa a amostra com Ctrl+C e repita o comando. Nenhuma conversa pode aparecer duas vezes.
