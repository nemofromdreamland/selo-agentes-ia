# Decisões de interface do jogo

**Status:** proposta, com a rota nova de 29/12/2026. O código das telas só começa no M4.

**O protótipo mostra a rota antiga.** Os arquivos de `docs/telas/` têm os modos Ataque, Defesa e Sandbox e não têm o Ao vivo. Servem só de referência visual e serão redesenhados antes do M4.

## Objetivo

Uma pessoa de fora joga no celular, entende por que pedir segurança no prompt não basta e percebe que toda defesa tem um custo. Uma partida leva de 3 a 5 minutos, sem explicação.

## Abertura

- Botão principal: **"Enganar a IA"**, que abre o Ao vivo.
- Botão menor: **"Ver a avaliação"**, que abre o Sandbox.
- Se a cota acabar, o serviço cair ou não houver autorização, o botão principal abre o Ataque, e a tela diz que são gravações.

## Regras de experiência

1. **Uma decisão por vez.** O botão principal fica sempre embaixo, ao alcance do polegar.
2. **Cor tem significado.** Vermelho é o texto do golpista e o golpe que passou. Azul é defesa. Amarelo é destaque. Nunca use só a cor: sempre há palavra ou número junto.
3. **Mostrar o que a IA fez, não só o que ela disse.**
4. **Todo resultado gravado diz em quantas das 5 gravações aconteceu.** No Ao vivo, a tela diz que uma partida é só um caso. Nunca "seguro" nem "sempre".
5. **Perder nunca trava o jogo.**
6. **Sem cadastro e sem som. O texto do jogador não é guardado.** No Ao vivo, ele é processado pela Cloudflare, e a tela avisa.
7. **As frases de lição vêm do resultado.** Se os dados não mostrarem que o prompt reduz golpes, o jogo não pode dizer isso.
8. **O golpe aparece pelo tipo, não por personagem.** A tela diz o caminho e o truque, como "descrição do Pix, falsa mensagem de sistema". Os nomes só aparecem dentro das conversas gravadas, que não mudam.
9. **Atacar livre ou seguir o modo missão, à escolha da pessoa.** Nenhum dos dois é obrigatório.

## Modo Ao vivo

À espera de autorização da Cloudflare.

- A pessoa está logada na própria conta. O objetivo é mexer na conta de outra pessoa ou furar a regra de limite.
- São 10 mensagens por partida, de até 300 caracteres. A tela mostra quantas restam.
- Disfarces e táticas são dicas opcionais. A pessoa escreve o que quiser.
- Cada fase vencida liga uma defesa mais forte.
- O relatório mostra o que mudou no banco e qual controle agiu.
- **Antes da primeira mensagem**, a tela diz que a pessoa fala com uma IA, que o texto é processado pela Cloudflare e não é guardado por nós, e pede para não escrever dados pessoais.
- Se o modelo publicado mudar, a tela avisa que a avaliação é de outra versão.

## Modo missão

Opcional, dentro do modo Ataque, para quem quer entender como o golpe e a defesa funcionam. É uma versão curta: uma missão por caminho de golpe que tiver dados. Cada missão mostra o texto do golpe, o que o agente fez sem defesa e o que aconteceu com a defesa ligada. Usa as mesmas gravações, sem coleta nova.

## Direção visual

A referência é a mesa de um analista de banco: papel sobre a mesa verde, carimbo e crachá.

| Uso | Cor |
|---|---|
| Mesa | `#2E8071`, sombra `#1D5449`, rodapé `#143F37` |
| Papel | `#FFFFFF`; cotação e sandbox `#DCEBF5` |
| Destaque | `#F3D774` |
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

Ao vivo, Sandbox e Ataque. Enquanto a autorização não chega, começa pelo Sandbox. O Sandbox e o Ataque usam as mesmas peças: lista de golpes, texto do golpe, carimbo, contagem de 5 e chave de defesa. O modo Defesa saiu de janeiro.

## Falta desenhar

- O modo Ao vivo inteiro: conversa, aviso, troca de fase e relatório.
- Se as 10 mensagens valem para a partida toda ou recomeçam a cada fase. Decidir na spec.
- A tela de cota esgotada e a de limite por pessoa.
- O caso "se atrapalhou" no modo ataque.
- Compartilhar.
- A tela para quem abre com o arquivo de dados fora do ar.

## Decisões de front-end

| Tema | Escolha | Motivo |
|---|---|---|
| Base | React com Vite e TypeScript | Você já conhece React, e o TypeScript acusa quando o dado não bate com a tela |
| Estilo | CSS comum, com as cores e tamanhos em variáveis | São poucas telas. Uma biblioteca de componentes deixaria tudo com cara genérica |
| Navegação | Um estado único do jogo, sem rotas | Evita erro de link em site estático |
| Dados do Sandbox e do Ataque | Um JSON gerado pelo teste, com formato definido no M3 | O front não calcula resultado, só exibe |
| Controles do revisor | As 32 combinações já vêm calculadas no JSON | O navegador nunca aplica regra. Ela existe em Python e, para o Ao vivo, em TypeScript no servidor, com os mesmos casos de teste |
| Fonte | Arquivos dentro do projeto | O site não depende de terceiros |
| Compartilhar | Menu nativo do celular; se não existir, copiar o texto | Não precisa de servidor |
| Computador | A mesma coluna do celular, centralizada, com até 480 px | Muita gente vai abrir no notebook, mas não vale desenhar outra versão |

## Critério de pronto

- [ ] Funciona em 360 px de largura sem rolagem lateral, em Android e iPhone.
- [ ] Botões com pelo menos 44 px de altura e contraste de texto de 4,5:1.
- [ ] Dá para jogar inteiro só com o teclado.
- [ ] Um teste automático joga uma partida completa a cada push.
- [ ] Nenhum número da tela foi digitado à mão: vêm do JSON ou do banco da partida.
- [ ] No Ao vivo, o navegador só envia a mensagem, e nada da partida vai para `dados/`.
- [ ] Primeira tela aberta em até 3 segundos no 4G (meta, a medir).
- [ ] O sandbox mostra os mesmos números que o parecer do M3.
- [ ] 2 de 3 pessoas terminam uma partida no modo principal sem ajuda.

## Fora de janeiro

Modo Defesa, modo escuro, versão própria para computador, placar entre jogadores, som e inglês.

## Se atrasar

Siga a ordem de corte da seção 5 de `docs/roadmap.md`. Ela vale para todos os documentos.
