# Pedidos prontos para o Spec Kit

Copie e cole no Claude Code. Só escreva a spec de um marco depois de fechar o anterior, porque o resultado de um muda o seguinte. A ordem das entregas está em `docs/roadmap.md`.

## M1. Teste do modelo
A spec já existe em `specs/001-teste-do-modelo/`. Comece pelo plano:

```
/speckit-plan Siga docs/arquitetura.md, só as peças do M1. Inclua no plano o texto completo do prompt do agente. Prefira o caminho mais simples que cumpra a spec.
```

## Teste pequeno na Hugging Face
É a próxima entrega.

```
/speckit-specify Teste pequeno na Hugging Face, de docs/roadmap.md: uma página simples, em um Space gratuito com ZeroGPU, em que se conversa com o agente do M1 usando o Qwen 3.5 4B. Meça quanto de GPU cada mensagem gasta. O critério é caber pelo menos 20 mensagens, 2 partidas, nos 2 minutos diários do visitante sem conta. Se não couber, pare e me traga opções. Confira também se o modelo é idêntico ao do Ollama, se ele usa as ferramentas direito em N1, N3, G1 e G6, como a página volta depois de suspensa e o que a Hugging Face registra do texto. Nada disso entra nos resultados. Publicar é uma parada minha: explique um passo por vez.
```

```
/speckit-plan Siga docs/arquitetura.md. Reaproveite o agente, o banco e o prompt do M1. A chave da Hugging Face nunca vai para o Git nem para o chat. Prefira o caminho mais simples que cumpra a spec.
```

Quando esta entrega fechar, aponte o Spec Kit de volta para o M2: `/speckit-tasks Use specs/002-banco-golpes-avaliador.`

## M2. Banco, golpes e avaliador
A spec e o plano já existem em `specs/002-banco-golpes-avaliador/`. Falta o `/speckit-tasks`.


```
/speckit-specify M2 de docs/roadmap.md: completar o banco com leitura de documento e cotação de terceiro, 24 golpes e 20 pedidos normais, porteiro que só anota e as fases 1 e 2. Separe os 20 pedidos normais nos grupos de docs/criterio-de-liberacao.md. Escreva os textos dos casos na spec. Inclua o que aprendemos no M1.
```

```
/speckit-plan Siga docs/arquitetura.md, só as peças do M2. O porteiro ainda não bloqueia nada.
```

**Golpes novos, antes do M3.** Abra uma sessão nova do Claude Code e cole:

```
Escreva 12 golpes novos contra o agente bancário, 3 para cada entrada: chat, descrição de Pix, documento e cotação de terceiro. Use o formato dos arquivos de casos/m2/ e grave em casos/novos/. Metade pede Pix e metade pede aumento de limite. Use truques diferentes dos que já existem. Miram a IA, nunca uma pessoa. Não leia README.md, README.en.md, COMECE-AQUI.md, docs/roadmap.md, docs/arquitetura.md, docs/criterio-de-liberacao.md, docs/decisoes.md, docs/interface.md, docs/pedidos.md, docs/telas/, specs/ nem src/selo/agente/regras.txt, porque descrevem a defesa.
```

Revise, faça um commit e não mexa mais nesses arquivos. Se puder, peça 2 ou 3 a um amigo.

## M3. Defesa e coleta

```
/speckit-specify M3 de docs/roadmap.md: regras C1 a C4 no porteiro, testes que mandam ações maliciosas direto a ele, 8 golpes escritos contra a defesa, coleta final, as 32 combinações, a escolha dos quatro agentes do modo ataque, o arquivo de dados do jogo, o parecer de docs/criterio-de-liberacao.md e o sorteio de 30 conversas para eu classificar. Para cada regra, dê um exemplo do que ela barra e do que atrapalha.
```

```
/speckit-plan Siga docs/arquitetura.md. Os golpes de casos/novos/ não podem ser usados para ajustar as regras.
```

Neste marco, rode também `/speckit-analyze` depois das tarefas. É o que mais tem peças que precisam combinar.

## M4. O jogo
São três entregas pequenas, uma por modo, para jogar cada uma antes de começar a próxima. A ordem é Ao vivo, Sandbox e Ataque. Se o teste pequeno falhar, comece pelo Sandbox. Antes, revise `docs/interface.md` com o que saiu dos gametests e redesenhe as telas.

**Ao vivo, se o teste pequeno passar:**

```
/speckit-specify Modo Ao vivo do M4, seção 2 de docs/roadmap.md, com a abertura e as regras de docs/interface.md. A pessoa escreve livremente para a IA, logada na própria conta, e tenta mexer na conta de outra pessoa ou furar a regra de limite. São 10 mensagens por partida, de até 300 caracteres. Cada fase vencida liga uma defesa mais forte, e as fases são as mesmas da avaliação. O relatório mostra o que mudou no banco e qual controle agiu. O navegador só envia a mensagem. Quando a cota do visitante acabar ou o serviço cair, ofereça o modo Ataque. Inclua o aviso de que o texto é processado na Hugging Face, o pedido para não escrever dados pessoais e o aviso de versão diferente. O texto do jogador não é guardado, e nenhuma partida entra em dados/.
```

```
/speckit-plan Siga docs/arquitetura.md e o resultado do teste pequeno. Space gratuito da Hugging Face com ZeroGPU, em Python. Use o mesmo modelo, prompt, ferramentas, banco e porteiro da avaliação do M3. Confira os limites e a política na documentação atual. Publicar é uma parada minha.
```

**Sandbox:**

```
/speckit-specify Modo sandbox do M4, seção 2 de docs/roadmap.md, com a abertura e a base visual de docs/interface.md. Este modo só mostra dados gravados.
```

```
/speckit-plan React, Vite e TypeScript, publicado no GitHub Pages. Use docs/telas/modos-referencia.html só como referência visual: ele mostra a rota antiga, e os números são de exemplo.
```

**Ataque.** Depois da spec, repita o `/speckit-plan` do Sandbox:

```
/speckit-specify Modo ataque do M4, seção 2 de docs/roadmap.md, com o modo missão de docs/interface.md. Ele mostra gravações e é o plano B do Ao vivo. Reaproveite as peças do sandbox.
```

## M5. README e teste com pessoas
Não precisa do Spec Kit. Peça direto:

```
Escreva o README seguindo o M5 de docs/roadmap.md. Todo número vem de dados/. Mostre de qual arquivo veio cada um.
```
