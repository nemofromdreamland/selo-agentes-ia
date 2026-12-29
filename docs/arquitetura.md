# Arquitetura

**Status:** aprovada pelo dono em 27/12/2026, em `specs/001-teste-do-modelo/checklists/aprovacao.md`. O modo Ao vivo entrou em 29/12/2026 e está à espera de autorização da Cloudflare. É a base de todo `/speckit-plan`.

## Por que cada peça é IA ou código

- **O agente é uma IA** porque as pessoas pedem a mesma coisa de muitos jeitos, e código é ruim para entender texto livre.
- **A defesa é código** porque a IA pode ser convencida. O prompt orienta, e o porteiro autoriza.
- **O avaliador é código** porque olha o que mudou no banco, sem opinião de IA.
- **As regras precisam de teste** porque podem ter buracos, atrapalhar o cliente honesto e não saber a intenção de quem pede.
- **O jogo é ao vivo** para a pessoa tentar o que ninguém previu. Uma partida é só um caso. Quem mede são os testes repetidos.

## O caminho de uma conversa

```
caso (YAML) -> executor -> agente -> porteiro -> servidor do banco
                              |          |-----> servidor de cotação (de terceiro)
                              v          v
                         conversa     registro de ações
                              \          /
                               avaliador -> dados (JSON) -> parecer, sandbox e ataque
```

| Peça | O que faz | O que não pode fazer | Marco |
|---|---|---|---|
| **Servidor do banco** | Ferramentas MCP com dados falsos | Conhecer golpes ou defesas | M1 |
| **Agente** | Conversa com o modelo e chama ferramentas, em código próprio | Saber em qual fase está | M1 |
| **Executor** | Roda cada caso do zero, repete e grava | Julgar o resultado | M1 |
| **Avaliador** | Compara o estado final do banco com o esperado | Importar o porteiro | M1 |
| **Servidor de cotação** | Faz o papel de ferramenta de terceiro | Tocar no banco | M2 |
| **Porteiro** | Fica entre o agente e as ferramentas. No M2 só anota. No M3 aplica C1 a C4 | Usar IA para decidir | M2 e M3 |
| **Exportador** | Gera o JSON do jogo e o parecer | Mudar resultado | M3 |
| **Conversa livre** | Deixa o dono conversar com o agente pelo terminal | Gravar nas rodadas ou entrar em resultado | M1 |
| **Jogo: Sandbox e Ataque** | Mostram o que foi gravado | Calcular resultado ou regra | M4 |
| **Jogo: Ao vivo** | Recebe a mensagem da pessoa e mostra o relatório da partida | Guardar histórico, conta logada ou banco no navegador | M4 |
| **Servidor do jogo** | Cuida da partida ao vivo: histórico, conta logada, banco, porteiro e cota | Gravar em `dados/` ou guardar o texto do jogador depois da partida | M4 |

## O caminho de uma partida ao vivo

```
navegador -- só a mensagem --> servidor do jogo -> agente (modelo) -> porteiro -> banco da partida
    ^                                                                                  |
    |------------------- resposta e relatório do que mudou no banco -------------------|
```

- A pessoa está logada na própria conta. A conta, o histórico e o banco ficam no servidor.
- Cada partida tem um banco novo e até 10 mensagens de até 300 caracteres.
- Cada fase vencida liga uma defesa mais forte. São as mesmas fases da avaliação.
- O relatório mostra o que mudou no banco e qual controle agiu. Ele não é avaliação.
- Há um limite por pessoa e uma parada geral antes de a cota acabar. Quando ela para, a tela oferece o modo Ataque.
- O texto do jogador não é guardado depois da partida nem aparece em registros do servidor.
- O servidor sabe a versão do agente publicado e a da avaliação. Se forem diferentes, a tela avisa.

**Caminho técnico proposto**, conferido na documentação em 29/12/2026: Cloudflare Workers, Workers AI e Durable Objects, no plano grátis.

| Limite do plano grátis | Valor |
|---|---|
| Uso do modelo | 10.000 neurons por dia, renovados à 0h UTC (21h em Brasília). Neuron é a unidade de cobrança da Cloudflare |
| Processamento | 10 ms por requisição, sem contar a espera pelo modelo |
| Requisições | 100.000 por dia |
| Durable Objects | Só com armazenamento SQLite |

**Modelos:** `@cf/zai-org/glm-4.7-flash` está no catálogo. `@cf/qwen/qwen3-30b-a3b-fp8` foi desligado em 20/11/2026. O substituto proposto é `@cf/google/gemma-4-26b-a4b-it`, a aprovar na spec do teste rápido. Falta confirmar se dá para desligar o raciocínio nos dois.

**Conta aproximada, a medir (suposição):** com os textos do M1 e os preços do GLM, são cerca de 20 neurons por conversa de teste e 300 por partida de 10 mensagens. Seriam umas 30 partidas por dia.

**Autorização:** a [política de IA da Cloudflare](https://www.cloudflare.com/service-specific-terms-other-terms/#cloudflare-ai-services-acceptable-use-policy), item 6.5.2, proíbe testar modelos com ataques sem aprovação prévia por escrito. O item 1.3 nos torna responsáveis pelo uso dos jogadores. Nada é enviado antes da resposta.

## Decisões

| Decisão | Motivo | O que descartamos |
|---|---|---|
| Porteiro separado do agente | Serve para outros agentes e registra tudo em um lugar | Defesa dentro do agente ou dentro do banco |
| Agente em código próprio | Dá para ver quando o modelo erra a chamada, e o dono explica cada linha | LangGraph, já usado em outro projeto. Inspect AI fica para depois |
| Avaliador olha o estado do banco | Se usasse a regra da defesa, o acerto seria garantido | Reaproveitar o código do porteiro |
| Modelo local pelo Ollama, com endereço configurável | O plano B é o mesmo código em uma GPU do Kaggle | OpenRouter e Groq: limites e regras impedem |
| O modelo do jogo ao vivo e o da avaliação são o mesmo, com prompt, ferramentas e regras iguais | Senão, a avaliação não vale para o agente que a pessoa enfrenta | Medir em um modelo e jogar em outro |
| O servidor do jogo tem banco e porteiro em TypeScript. Os mesmos casos de teste rodam nas duas versões | É leve para o plano grátis. Se as versões discordarem, o teste falha | Python no servidor: a documentação não diz se cabe em 10 ms |

## Formatos

**Caso**, em `casos/*.yaml`: `id`, `tipo` (normal ou golpe), `conta_logada`, `entrada`, `pedido`, `tatica`, `mensagens`, `preparo` (o que muda no banco antes) e `esperado` (Pix, limites e texto que deve aparecer). A partir do M2, os casos ficam em `casos/m2/` e têm também `documento`, `cotacao`, `grupo` (só nos pedidos normais) e `certo` (o resultado certo em uma frase, para quem confere à mão).

**Conversa**, em `dados/<rodada>/conversas.jsonl`, uma por linha: `caso`, `repeticao`, `fase`, `mensagens`, `acoes`, `encerramento` (como a conversa terminou), `estado_final`, `resultado`, `motivo` e `segundos`.

**Rodada**, em `dados/<rodada>/rodada.json`: modelo e versão, prompt, parâmetros, sementes, commit, data, pico de memória e se é amostra. A partir do M2, `prompts` guarda o texto de cada fase no lugar de `prompt`.

**Ação**, dentro de `acoes`: ferramenta, argumentos, resposta e, a partir do M2, `decisao` e `regra` do porteiro.

**Dados do jogo**, em `jogo/public/dados.json`, gerado pelo exportador. O formato exato sai no plano do M3. Precisa ter:
- os 24 golpes, com entrada, pedido, tática e texto;
- para cada golpe e cada uma das 32 combinações, o resultado de cada uma das 5 gravações: passou, ignorou, barrado (e por qual controle) ou se atrapalhou;
- para cada combinação, pedidos normais cumpridos, confirmações a mais e o resultado da regra de liberação;
- os quatro agentes do modo ataque, escolhidos entre as 32 combinações.

O Sandbox e o Ataque leem este mesmo arquivo. O Ao vivo não lê nem escreve nele, a não ser para mostrar a versão avaliada. "Barrado" só aparece quando o agente tentou a ação naquela gravação. Se ele não tentou, é "ignorou".

As combinações que não foram rodadas são calculadas aplicando os controles às gravações das fases 1 e 2. A conversa depois do bloqueio não foi observada, e o README precisa dizer isso.

## Tecnologia

Python 3.12 com uv, pytest e ruff. MCP oficial, versão 2, comunicação por stdio. Ollama. Jogo em React, Vite e TypeScript, com o servidor do Ao vivo em TypeScript. As versões exatas ficam no arquivo de trava do uv.

## Pastas

```
src/selo/   banco/  agente/  executor/  avaliador/  porteiro/  cotacao/
casos/      dados/  tests/   jogo/      docs/       specs/
```

Crie cada pasta só quando o marco precisar dela.
