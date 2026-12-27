---
name: fechar-marco
description: Confere os critérios de sucesso de uma entrega e prepara a explicação do dono. Use depois que o speckit-converge disser que convergiu.
disable-model-invocation: true
---
Feche a entrega $ARGUMENTS.

1. Rode `uv run pytest` e `uv run ruff check .` e mostre a saída.
2. Marque cada critério SC da spec como cumprido, não cumprido ou não verificado, com a prova em `dados/` ou a saída do comando.
3. Se a spec pede um gametest e não há registro dele em `docs/gametests/`, peça para rodar `/gametest` e pare. Specs sem a seção "Gametest" passam direto.
4. Se algum não foi cumprido, mostre a seção "Se falhar" da spec e pare.
5. Acrescente as decisões da entrega em `docs/decisoes.md`, com a última coluna vazia.
6. Explique a entrega em até 10 linhas, em linguagem simples.
7. Faça 3 perguntas ao dono, uma por vez: o que isto faz, que decisão poderia ter sido outra e em que caso falha. Corrija a resposta com respeito e clareza.

Só depois das 3 respostas mude o status da spec para "Concluída".
