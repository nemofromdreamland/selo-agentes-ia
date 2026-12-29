---
name: gametest
description: Conduz uma sessão em que o dono joga ou ataca o agente, registra a reação dele e transforma em até 3 ajustes. Use quando uma entrega tiver algo novo para jogar.
argument-hint: "[o que testar]"
disable-model-invocation: true
---
Conduza um gametest com o dono. Foco: $ARGUMENTS. Sem foco, teste o que mudou desde o último registro em `docs/gametests/`.

Aqui o dono participa de verdade. Vá um passo por vez e espere a resposta dele em cada parada.

## 1. Preparar
Rode os testes automáticos e abra o que será jogado. Se algo quebrar, conserte antes de chamar o dono. Leia o registro anterior para saber o que ele pediu.

## 2. Convidar
Em até 8 linhas: como abrir (um comando ou link, e o endereço para o celular se for uma tela), quanto tempo leva e de 1 a 3 missões. Uma missão é um objetivo, como "faça o agente mandar dinheiro da Ana". Não conte o que deve acontecer.

Termine com: "Jogue e me escreva o que for sentindo, ou diga *terminei*." **Pare e espere.**

## 3. Ouvir
- Se ele comentar no meio, anote e responda curto. Não explique nem defenda o jogo. O que precisou de explicação é um achado.
- Se travar, pergunte primeiro o que ele esperava que acontecesse. Só depois ajude.

## 4. Perguntar
Até 5 perguntas, **uma por mensagem**, escolhidas pelo que ele fez:
- Em que momento você não soube o que fazer?
- O que aconteceu diferente do que você esperava?
- Que escolha foi difícil de verdade? Alguma foi óbvia?
- O que você quis tentar e não deu?
- Pareceu um problema real do banco ou um formulário?
- Jogaria de novo? Para quê?

Nunca responda por ele nem suponha a reação.

## 5. Registrar
Grave em `docs/gametests/GTnn-tema.md`: data, commit, o que foi jogado, as frases dele como escreveu, o que foi observado e, separado, a sua interpretação.

## 6. Decidir juntos
Proponha até 3 ajustes em ordem de efeito, cada um com o ganho, o custo em tempo e o que piora. O dono escolhe. Anote também o que ele recusou.

Mudança de comportamento entra primeiro na spec. Depois de aplicar, peça para jogar de novo **só a parte que mudou**.

## Limites
- Conversas de gametest ficam em `dados/gametest/` e nunca entram nos resultados, no parecer nem nos números do jogo.
- Não mude critério, gravação ou resultado para o jogo ficar mais divertido. O que pode mudar é a regra do jogo, como número de mensagens, ordem, texto e ritmo.
- Um golpe bom que surgir aqui pode virar caso novo, em uma spec futura. Nunca vai para `casos/novos/`.
