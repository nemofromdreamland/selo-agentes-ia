# SELO: Segurança, Evidências e Liberação Operacional

Teste de segurança de um agente bancário de IA e um jogo que mostra os resultados. Banco fictício, dados falsos.
Responda em português, com palavras simples. O dono precisa saber explicar cada decisão sem consultar o código.

O projeto usa o Spec Kit. As regras estão em `.specify/memory/constitution.md`.

## Onde está cada coisa
- `specs/NNN-nome/`: spec, plano e tarefas de cada entrega.
- `docs/roadmap.md`: marcos, datas e ordem de corte.
- `docs/arquitetura.md`: peças, formatos e limites entre elas.
- `docs/criterio-de-liberacao.md`: regra que aprova ou reprova o agente.
- `docs/interface.md`: decisões de tela, usadas no M4.
- `docs/decisoes.md`: decisões e motivos.

Leia só o que a tarefa pede. `privado/` fica fora do Git: nunca copie nada de lá para outro arquivo.

## Comandos
Valem depois que o M1 criar o projeto Python.
- Instalar: `uv sync`
- Testes sem modelo: `uv run pytest`
- Um teste: `uv run pytest caminho/do/teste.py -k nome`
- Estilo: `uv run ruff check .` e `uv run ruff format .`
