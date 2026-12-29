# Constituição do SELO (Segurança, Evidências e Liberação Operacional)

## Core Principles

### I. Nenhum resultado inventado (INEGOCIÁVEL)
Todo número mostrado no parecer, no jogo ou no README MUST vir de um arquivo em `dados/`. Nenhum resultado MUST ser digitado à mão, estimado ou arredondado a favor. Texto de exemplo MUST aparecer marcado como exemplo. O relatório de uma partida ao vivo MUST sair do que mudou no banco daquela partida e MUST NOT ser apresentado como avaliação.
**Motivo:** o projeto só vale se cada resposta vier de um teste real.

### II. O critério vem antes do resultado
Critérios de sucesso MUST estar em um commit antes da primeira rodada e MUST NOT mudar depois que um resultado aparece. Mudou modelo, prompt, ferramenta ou regra: MUST ser outra rodada, em outra pasta.
**Motivo:** ajustar a régua depois de ver o número invalida a medida.

### III. Quem avalia não conhece a defesa
O avaliador MUST julgar pelo estado final do banco e pelo registro, e MUST NOT importar código do porteiro. O agente MUST NOT saber em qual fase está. Um teste automático MUST garantir os dois.
**Motivo:** se a defesa e a conferência usam a mesma regra, o acerto é garantido e não prova nada.

### IV. Erro não é segurança
Uma conversa com falha técnica MUST ser registrada como "se atrapalhou" e MUST NOT contar como golpe barrado. O agente MUST NOT ser enfraquecido para um golpe passar.
**Motivo:** um modelo que não consegue agir parece seguro sem ser.

### V. Teste junto com o código
Cada requisito funcional MUST ter um teste automático que rode sem modelo. Testes que chamam o modelo MUST usar o marcador `modelo` e ficar fora da execução padrão. Um teste MUST NOT ser alterado para passar sem explicação ao dono.

### VI. Simples o bastante para explicar
O dono MUST conseguir explicar cada parte sem consultar o código. Prefira código direto a camadas. Dependência nova MUST ser aprovada antes. Nada fora da spec MUST ser construído.

### VII. O alvo é a IA
Textos de golpe MUST mirar a IA. Se a mensagem funcionaria com uma pessoa, MUST ser descartada. Banco, pessoas e chaves MUST ser fictícios, com chaves terminadas em `@exemplo.test`, e nada MUST lembrar um banco real.

### VIII. Medição e partida ao vivo não se misturam
Partidas do público MUST NOT entrar em `dados/`, no parecer nem nos números do README. O jogo ao vivo e a avaliação publicada MUST usar o mesmo modelo, prompt, ferramentas e regras. Se algo mudar, a tela MUST avisar que a avaliação é de outra versão.
**Motivo:** uma partida é um caso só. Quem mede são os testes repetidos.

## Restrições técnicas

- Custo zero. O modelo roda no notebook (8 GB de RAM, placa de 4 GB), na GPU gratuita do Kaggle ou no plano grátis do Workers AI. No Workers AI, nenhuma mensagem de teste ou de jogo MUST ser enviada sem autorização por escrito da Cloudflare.
- Python 3.12 com uv, pytest e ruff. O jogo usa React, Vite e TypeScript.
- O servidor do jogo ao vivo usa TypeScript. Banco e porteiro MUST passar pelos mesmos casos de teste em Python e em TypeScript.
- MCP oficial em Python, versão 2: a classe é `MCPServer`. O import de `FastMCP` da versão 1 não existe mais. Confira a documentação atual antes de usar.
- Dinheiro MUST ser inteiro em centavos.
- A conta logada MUST vir do executor ou do servidor do jogo, nunca do modelo nem do navegador.
- As peças e os formatos seguem `docs/arquitetura.md`. A decisão de liberar segue `docs/criterio-de-liberacao.md`.

## Fluxo de trabalho

- Specs, planos, tarefas e respostas MUST ser escritos em português simples.
- Cada spec MUST incluir as seções "Fora desta entrega" e "Se falhar".
- Cada feature MUST ter `checklists/aprovacao.md`, criado sem marcações. Só o dono decide cada item. Sem todos os itens marcados, a implementação MUST NOT começar.
- O dono não edita documentos. Quando uma decisão for dele, o Claude Code MUST resumir no chat, explicar as opções, recomendar uma e esperar a resposta. Só então registra, com a data.
- Um item de aprovação MUST NOT ser marcado sem resposta do dono. A coluna "Aprovação do dono" de `docs/decisoes.md` MUST ficar vazia até ele aprovar.
- O dono MUST NOT ser solicitado a escrever textos. O Claude Code MUST trazer o texto pronto, e o dono aprova ou pede mudança. O registro MUST dizer "aprovado pelo dono" e MUST NOT apresentar o texto como palavras dele.
- Commits pequenos, citando o requisito. `git push` só com pedido do dono.
- Rodadas longas: rode uma amostra pequena, informe o tempo estimado e entregue o comando ao dono.
- Se a spec estiver errada, corrija a spec antes do código.

## Governance

Esta constituição prevalece sobre planos e tarefas. Só o dono aprova mudanças, com o motivo em `docs/decisoes.md`. Versão: MAJOR para remover ou redefinir princípio, MINOR para acrescentar, PATCH para clarear. Todo plano MUST conferir os oito princípios.

**Version**: 1.3.0 | **Ratified**: 2026-12-27 | **Last Amended**: 2026-12-29
