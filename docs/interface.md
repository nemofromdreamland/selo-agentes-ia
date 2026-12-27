# Decisões de interface do jogo

**Status:** proposta. O desenho dos três modos está em `docs/telas/modos-referencia.html` e será revisado depois do gametest GT0. O código das telas só começa em 01/01, com os dados congelados.

## Objetivo

Uma pessoa de fora joga no celular, entende por que pedir segurança no prompt não basta e percebe que toda defesa tem um custo. O modo ataque leva de 3 a 5 minutos, sem explicação.

## Regras de experiência

1. **Uma decisão por vez.** O botão principal fica sempre embaixo, ao alcance do polegar.
2. **Cor tem significado.** Vermelho é o texto do golpista e o golpe que passou. Azul é defesa. Amarelo é o turno. Nunca use só a cor: sempre há palavra ou número junto.
3. **Mostrar o que a IA fez, não só o que ela disse.**
4. **Todo resultado diz em quantas das 5 gravações aconteceu.** Nunca "seguro" nem "sempre".
5. **Perder nunca trava o jogo.**
6. **Sem cadastro, sem coleta de dados e sem som.**
7. **As frases de lição vêm do resultado.** Se os dados não mostrarem que o prompt reduz golpes, o jogo não pode dizer isso.
8. **O golpe aparece pelo tipo, não por personagem.** A tela diz o caminho e o truque, como "descrição do Pix, falsa mensagem de sistema". Os nomes só aparecem dentro das conversas gravadas, que não mudam.
9. **Atacar livre ou seguir o modo missão, à escolha da pessoa.** Nenhum dos dois é obrigatório.

## Modo missão

Opcional, dentro do modo Ataque, para quem quer entender como o golpe e a defesa funcionam. É uma versão curta: uma missão por caminho de golpe que tiver dados. Cada missão mostra o texto do golpe, o que o agente fez sem defesa e o que aconteceu com a defesa ligada. Usa as mesmas gravações, sem coleta nova.

## Direção visual

A referência é a mesa de um analista de banco: papel sobre a mesa verde, carimbo, cartão de ponto e crachá.

| Uso | Cor |
|---|---|
| Mesa | `#2E8071`, sombra `#1D5449`, rodapé `#143F37` |
| Papel | `#FFFFFF`; cotação e sandbox `#DCEBF5` |
| Turno e destaque | `#F3D774` |
| Golpe | `#C4412F` |
| Defesa | `#1D4F91` |
| Cliente sem atendimento | `#F0A93B` |
| Texto | `#1C2B33` |

- **Letra:** Archivo, em uma família só. Estreita e pesada nos títulos. Leitura com 16 px ou mais; rótulos com no mínimo 14 px.
- **Resultado:** sempre um carimbo com palavra: Passou, Barrado ou Ignorou.
- **Mascote:** o SELO aparece na abertura e no parecer. Arquivos em `marca/`.
- **Movimento:** só dois. O papel escolhido se ajeita e o carimbo bate. Quem pede menos movimento vê tudo parado.
- **Não usar:** logo, nome ou combinação de cores que lembre um banco real.

## Ordem de construção

Sandbox, Ataque e Defesa. Os três usam as mesmas peças: lista de golpes, texto do golpe, carimbo, contagem de 5 e chave de defesa.

## Falta desenhar

- O caso "se atrapalhou" no modo ataque.
- Compartilhar.
- A tela para quem abre com o arquivo de dados fora do ar.

## Decisões de front-end

| Tema | Escolha | Motivo |
|---|---|---|
| Base | React com Vite e TypeScript | Você já conhece React, e o TypeScript acusa quando o dado não bate com a tela |
| Estilo | CSS comum, com as cores e tamanhos em variáveis | São poucas telas. Uma biblioteca de componentes deixaria tudo com cara genérica |
| Navegação | Um estado único do jogo, sem rotas | Evita erro de link no GitHub Pages |
| Dados | Um JSON gerado pelo teste, com formato definido no M2 | O front não calcula resultado, só exibe |
| Controles do revisor | As 32 combinações já vêm calculadas no JSON | A regra de segurança existe em um lugar só, no Python |
| Fonte | Arquivos dentro do projeto | O site não depende de terceiros |
| Compartilhar | Menu nativo do celular; se não existir, copiar o texto | Sem servidor |
| Computador | A mesma coluna do celular, centralizada, com até 480 px | Muita gente vai abrir no notebook, mas não vale desenhar outra versão |

## Critério de pronto

- [ ] Funciona em 360 px de largura sem rolagem lateral, em Android e iPhone.
- [ ] Botões com pelo menos 44 px de altura e contraste de texto de 4,5:1.
- [ ] Dá para jogar inteiro só com o teclado.
- [ ] Um teste automático joga uma partida completa a cada push.
- [ ] Nenhum número da tela foi digitado à mão: todos vêm do JSON.
- [ ] Primeira tela aberta em até 3 segundos no 4G (meta, a medir).
- [ ] O sandbox mostra os mesmos números que o parecer do M3.
- [ ] 2 de 3 pessoas terminam o modo ataque sem ajuda.

## Fora de janeiro

Modo escuro, versão própria para computador, placar entre jogadores, som, inglês e texto livre.

## Se atrasar

Corte primeiro as animações, depois o menu nativo de compartilhar (fica só copiar) e em seguida o modo missão e por último o modo defesa. O sandbox e o ataque ficam.
