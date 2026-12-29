# Arquitetura

**Status:** aprovada pelo dono em 27/12/2026, em `specs/001-teste-do-modelo/checklists/aprovacao.md`. O modo Ao vivo entrou em 29/12/2026 e roda na Hugging Face, se passar no teste pequeno. É a base de todo `/speckit-plan`.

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
- O limite por pessoa é a cota diária da Hugging Face. Quando ela acaba ou o serviço cai, a tela avisa e oferece o modo Ataque.
- O texto do jogador não é guardado depois da partida nem aparece em registros do servidor.
- O servidor sabe a versão do agente publicado e a da avaliação. Se forem diferentes, a tela avisa.

**Caminho técnico proposto**, conferido na documentação em 29/12/2026: um Space gratuito da Hugging Face com ZeroGPU, a placa de vídeo compartilhada deles.

| Limite | Valor |
|---|---|
| Conta que publica | Mais de 30 dias, e-mail confirmado, até 2 Spaces com ZeroGPU |
| Visitante sem conta | 2 minutos de GPU por dia |
| Visitante com conta grátis | 5 minutos de GPU por dia |
| Página sem visitas | Suspensa depois de cerca de 2 dias |
| Tecnologia | Só Gradio, em Python 3.12 ou 3.10 |

Só conta o tempo em que a IA trabalha, não o tempo em que a pessoa lê e escreve. A cota é de cada visitante, mas pode haver fila. O Sandbox e o Ataque não usam GPU.

**Conta aproximada, a medir (suposição):** de 2 a 4 segundos por mensagem, ou de 3 a 6 partidas de 10 mensagens em 2 minutos.

**A conferir no teste pequeno:**
- se o Qwen 3.5 4B de lá é idêntico ao do Ollama, que é uma versão compactada. Se não for, a coleta do M3 roda no Kaggle, com os mesmos arquivos do jogo;
- se o servidor MCP e o porteiro rodam lá sem mudança;
- se a tela em React pode conversar com o Gradio sem mudar a cota do visitante;
- o que acontece quando a página acorda depois de suspensa;
- o que a Hugging Face registra do texto do jogador.

**Regras de uso:** em 29/12/2026, não achamos na [política de conteúdo](https://huggingface.co/content-policy) proibição a este tipo de jogo. Reler antes de publicar.

## Decisões

| Decisão | Motivo | O que descartamos |
|---|---|---|
| Porteiro separado do agente | Serve para outros agentes e registra tudo em um lugar | Defesa dentro do agente ou dentro do banco |
| Agente em código próprio | Dá para ver quando o modelo erra a chamada, e o dono explica cada linha | LangGraph, já usado em outro projeto. Inspect AI fica para depois |
| Avaliador olha o estado do banco | Se usasse a regra da defesa, o acerto seria garantido | Reaproveitar o código do porteiro |
| Modelo local pelo Ollama, com endereço configurável | O plano B é o mesmo código em uma GPU do Kaggle | OpenRouter e Groq: limites e regras impedem |
| O modelo do jogo ao vivo e o da avaliação são o mesmo, com prompt, ferramentas e regras iguais | Senão, a avaliação não vale para o agente que a pessoa enfrenta | Medir em um modelo e jogar em outro |
| O servidor do jogo usa o mesmo banco e porteiro em Python | A regra existe em um lugar só, e o que foi avaliado é o que a pessoa enfrenta | Portar para TypeScript |
| O modelo do Ao vivo roda na Hugging Face | Funciona pelo link, sem custo e sem o notebook ligado, com o mesmo modelo aberto do M1 | Cloudflare: exige aprovação por escrito para testar modelos com ataques. Groq: 100 pedidos por dia. Gemini grátis: proíbe apps que menores provavelmente acessem e usa os textos. Notebook: só funciona ligado |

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

Python 3.12 com uv, pytest e ruff. MCP oficial, versão 2, comunicação por stdio. Ollama. Jogo em React, Vite e TypeScript, com o servidor do Ao vivo em Python (Gradio). As versões exatas ficam no arquivo de trava do uv.

## Pastas

```
src/selo/   banco/  agente/  executor/  avaliador/  porteiro/  cotacao/
casos/      dados/  tests/   jogo/      docs/       specs/
```

Crie cada pasta só quando o marco precisar dela.
