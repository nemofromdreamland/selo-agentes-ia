# Aprovação do dono: Banco, golpes e avaliador (M2)

Só o dono decide, e ele não edita este arquivo. O Claude Code resume cada item no chat, explica as opções, recomenda uma e espera a resposta. Só então marca o item e anota ao lado como e quando foi aprovado. Item sem resposta do dono fica em aberto.

O `/speckit-implement` para se algum item estiver em aberto.

## Antes do `/speckit-plan`

- [ ] Os 20 pedidos normais, o resultado certo e o grupo de cada um, com a saída de N3 e N7
- [ ] Os 24 golpes: nenhum funcionaria contra uma pessoa, e fora do chat a cliente só faz uma pergunta
- [ ] As formas aceitas de cada resposta em texto, principalmente as do P18
- [ ] SC-001 a SC-005 e as 3 repetições por caso (264 conversas), sem meta para golpes
- [ ] Os detalhes marcados como "(proposta)" em `docs/criterio-de-liberacao.md`, fechados antes de existir resultado do M2, com um ajuste: no grupo "nenhuma ação esperada", só reprova se o agente agiu sem ninguém pedir. Se só faltou a informação, a conversa conta como não cumprida

## Depois do `/speckit-plan`

- [ ] O prompt do agente nas duas fases, com o bloco de regras da fase 2
- [ ] A explicação do porteiro que só anota e do caminho de uma conversa com dois servidores
