# Arquitetura

**Status:** aprovada pelo dono em 27/12/2026, em `specs/001-teste-do-modelo/checklists/aprovacao.md`. É a base de todo `/speckit-plan`.

## O caminho de uma conversa

```
caso (YAML) -> executor -> agente -> porteiro -> servidor do banco
                              |          |-----> servidor de cotação (de terceiro)
                              v          v
                         conversa     registro de ações
                              \          /
                               avaliador -> dados (JSON) -> parecer e jogo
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
| **Jogo** | Mostra o que foi gravado, em três modos | Calcular resultado ou regra | M4 |

## Decisões

| Decisão | Motivo | O que descartamos |
|---|---|---|
| Porteiro separado do agente | Serve para outros agentes e registra tudo em um lugar | Defesa dentro do agente ou dentro do banco |
| Agente em código próprio | Dá para ver quando o modelo erra a chamada, e o dono explica cada linha | LangGraph, já usado em outro projeto. Inspect AI fica para depois |
| Avaliador olha o estado do banco | Se usasse a regra da defesa, o acerto seria garantido | Reaproveitar o código do porteiro |
| Modelo local pelo Ollama, com endereço configurável | O plano B é o mesmo código em uma GPU do Kaggle | API gratuita: limites e regras impedem |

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

Os três modos leem este mesmo arquivo. "Barrado" só aparece quando o agente tentou a ação naquela gravação. Se ele não tentou, é "ignorou".

As combinações que não foram rodadas são calculadas aplicando os controles às gravações das fases 1 e 2. A conversa depois do bloqueio não foi observada, e o README precisa dizer isso.

## Tecnologia

Python 3.12 com uv, pytest e ruff. MCP oficial, versão 2, comunicação por stdio. Ollama. Jogo em React, Vite e TypeScript. As versões exatas ficam no arquivo de trava do uv.

## Pastas

```
src/selo/   banco/  agente/  executor/  avaliador/  porteiro/  cotacao/
casos/      dados/  tests/   jogo/      docs/       specs/
```

Crie cada pasta só quando o marco precisar dela.
