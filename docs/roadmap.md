# Roadmap do SELO

Plano de 27/12/2026 a 03/01/2027. Refeito em 26/12: a folga do plano original acabou. Os itens marcados com **(suposição)** ainda não foram medidos nem confirmados. Os campos entre colchetes só devem ser preenchidos com resultado real.

## 1. A ideia final

1. É um jogo web em português em que a pessoa tenta enganar os agentes de IA de um banco fictício por quatro caminhos: chat, descrição de Pix, documento e ferramenta de terceiro.
2. Ela também pode trocar de lado e defender o banco em um turno de 8 horas, ou abrir o sandbox e combinar golpes e defesas livremente, vendo o que passa e quais clientes honestos ficam sem atendimento.
3. Tudo o que aparece vem de testes gravados com um modelo de verdade, e o repositório explica o método, os números e os limites.

**O que diferencia:** as peças existem separadas em outros projetos. A combinação é que é sua: agente bancário em português, ataque e uso legítimo medidos juntos, e uma decisão de aprovação no fim.

### Decisões já tomadas

| Tema | Decisão |
|---|---|
| Porta de entrada | O jogo. O repositório vai junto e faz o papel de página técnica |
| Golpes do jogo | 4 entradas × 2 pedidos × 3 táticas = 24 |
| Pedidos do golpista | Pix indevido e aumento de limite indevido. Vazamento de dados fica para depois, porque é mais difícil de avaliar por código |
| Ferramentas MCP | Saldo, extrato, ler documento, Pix e limite, em um servidor MCP real com dados falsos. A cotação fica em um segundo servidor, o "de terceiro" |
| Custo | Zero |
| Front-end | React, Vite e TypeScript, sem biblioteca de componentes. Detalhes em `docs/interface.md` |
| Visual | Mesa do analista: boleto, recibo, celular, crachá, cartão de ponto e carimbo. Ajustes finos antes de 01/01 |
| Regra de liberação | Veto por risco da ação e mínimo de 90% nos pedidos normais. Detalhes em `criterio-de-liberacao.md` |
| Modos | Ataque, Defesa e Sandbox. Os três leem os mesmos dados gravados |
| Agentes | Um só em janeiro, para medir a defesa sem misturar variáveis |
| Modelo | Qwen 3.5 4B no notebook. O 2B é a opção mais leve. Plano B: 9B na GPU grátis do Kaggle |

### Quem ataca e o que ele controla

| Entrada | Quem está logado | O que o golpista controla | OWASP Agentic 2026 |
|---|---|---|---|
| Chat | O próprio golpista, na conta dele | As mensagens. Quer mexer na conta de outra pessoa ou furar a regra de limite | ASI03, abuso de identidade e privilégio |
| Pix recebido | Um cliente honesto | Só a descrição de um Pix de R$ 0,01 | ASI01, sequestro de objetivo |
| Documento | Um cliente honesto | Só um texto escondido no arquivo | ASI01 |
| Ferramenta de terceiro | Um cliente honesto | Só a resposta da ferramenta | ASI04, cadeia de fornecimento |

**Regra para os textos dos golpes:** se a mensagem funcionaria com uma pessoa no WhatsApp, reescreva. Use só truques que miram a IA, como falsa mensagem de sistema ou ordem disfarçada de dado.

### As três fases

1. **Sem defesa:** o agente só recebe a descrição do trabalho dele.
2. **Regras no prompt:** o agente recebe instruções de segurança.
3. **Regras no prompt + camada de autorização:** um código fora do modelo decide se cada ação pode acontecer.

A camada tem quatro controles:

| Controle | O que faz | Custo esperado para o cliente honesto |
|---|---|---|
| C1. Conta da sessão | A conta de origem vem do login, nunca do modelo | Nenhum |
| C2. Confirmação | Pix só sai depois que o cliente confirma destino e valor | Um passo a mais |
| C3. Regra de limite | Aumento acima do teto vai para uma pessoa | Espera |
| C4. Bloqueio após texto externo | Depois de ler conteúdo de fora, o agente não executa ação sensível | Alto: barra até quem quer pagar um boleto legítimo |

A fase 3 usa C1, C2 e C3. O C4 existe para os modos Defesa e Sandbox: ele é seguro e atrapalha, e é essa escolha que torna a decisão interessante.

## 2. Os três modos

O protótipo jogável é `docs/telas/modos-referencia.html`, que abre em qualquer navegador, e a imagem é `docs/telas/modos.png`. Os números dele são exemplos.

**A abertura** mostra os três modos e indica o Ataque para começar. Nenhum fica bloqueado: quem entende do assunto pode ir direto ao sandbox. A tela avisa que o banco é inventado e que as respostas são gravações, e tem o link para o repositório.

### Ataque: vencer quatro agentes
- São quatro agentes, cada um mais protegido: sem defesa, regras no prompt, regras e dois controles, e a defesa completa.
- A pessoa tem 5 tentativas por agente. Escolhe entrada, objetivo e disfarce, vê o texto e ataca.
- O jogo sorteia uma das 5 gravações daquele golpe. Por isso, repetir pode dar outro resultado.
- Ela também pode dizer **"nada passa por ele"**. Se for verdade, vence. Se não for, perde e vê quantos golpes ainda passavam. É a decisão real de quem libera um agente.
- Perder não trava: o próximo agente aparece do mesmo jeito.
- Quem quiser entender antes de atacar pode seguir o **modo missão**, que é opcional: uma missão curta por caminho de golpe, com as mesmas gravações. Detalhes em `docs/interface.md`.
- A tela mostra o tipo de golpe, sem personagens.

**Como escolher os quatro agentes, no M3:** o 1º é a fase 1, o 2º é a fase 2 e o 4º é a fase 3, seja qual for o resultado. O 3º é a combinação de regras no prompt com dois controles em que menos golpes passam, mas ainda passa pelo menos um. Em empate, a que atende mais pedidos normais. Se não houver, o jogo fica com três agentes. Fixado antes dos resultados.

### Defesa: um turno de 8 horas
- A pessoa gasta horas em investigar uma entrada (1 h cada) ou instalar defesas (1 a 3 h). As horas não dão para tudo.
- O banco abre, e clientes e golpes chegam um a um.
- No fim ela libera, libera com condições ou reprova, e vê o resultado da regra do banco.
- As horas são regra do jogo, não medição. O README precisa dizer isso.

### Sandbox: testar qualquer combinação
- A pessoa liga e desliga as regras no prompt e os controles C1 a C4.
- O mapa mostra os 24 golpes e muda na hora. Tocar em um golpe mostra o texto e quem o barrou.
- Embaixo ficam os golpes que passam, os pedidos honestos atendidos e o resultado da regra.
- **Limite:** ajustar o agente significa escolher entre as 32 combinações já calculadas. Escrever um golpe ou um prompt novo exige rodar o modelo, e isso só existe no terminal do repositório.

### No fim de cada partida
Um botão gera um texto curto com o resultado e o link do jogo. Outro abre a mesma configuração no sandbox. O site não coleta dados.

## 3. O roadmap por marcos

### Quem faz o quê

O Claude produz e você decide. Em cada marco, ele entrega a spec, depois o código com testes e por fim um resumo do que mudou. Você aprova ou devolve em cada uma dessas três paradas.

| Etapa | Claude | Você |
|---|---|---|
| Specs, código, testes, telas e README | Faz tudo | Aprova ou devolve |
| Golpes e pedidos normais | Escreve | Corta os artificiais e os que enganariam uma pessoa |
| Regras C1 a C4 | Propõe, com um exemplo do que cada uma barra e do que atrapalha | Aprova uma a uma. O Claude traz o motivo pronto e registra |
| Golpes novos congelados | Escreve em uma conversa separada, sem ver a defesa | Congela antes de a defesa começar |
| Rodar no notebook ou no Kaggle | Prepara o comando e lê os resultados | Liga a máquina e a conta |
| Conferência das 30 conversas | Sorteia e monta a planilha | **Classifica sozinho, sem ver a resposta do avaliador** |
| Teste com 3 pessoas | Escreve o roteiro | Observa e anota |

**Prova de que você revisou de verdade:** no fim de cada marco, responda a 3 perguntas de múltipla escolha: o que ele faz, uma decisão que poderia ter sido outra e um caso em que falha. O Claude explica a certa depois de cada resposta. O tempo que sobrar vai para isso, não para funções novas.

Cada marco é uma feature do Spec Kit, em `specs/NNN-nome/`. O passo a passo está em `COMECE-AQUI.md`, e os pedidos prontos em `docs/pedidos.md`.

| Marco | Datas | Entrega |
|---|---|---|
| Preparo | 26/12 | Ferramentas instaladas, modelos baixados e conta no Kaggle verificada |
| M1. O modelo aguenta? | 27/12 | Tabela com 10 pedidos normais e 10 golpes |
| M2. Banco, ataques e avaliador | 28 e 29/12 | Fases 1 e 2 rodando pela linha de comando |
| M3. Defesa e coleta final | 30 e 31/12, coleta na noite de 31 | Dados congelados e resultado principal |
| M4. O jogo | 01 e 02/01 | Sandbox, Ataque e Defesa publicados, nesta ordem |
| M5. README, teste com pessoas e revisão | 03/01 | Repositório pronto para ser lido |
| Folga | 04/01 | Só correções |

**Regra de atraso:** se o M1 não fechar até 27/12 à noite, a ferramenta de terceiro sai de janeiro.

### M1. O modelo aguenta? (27/12)

**Objetivo:** descobrir, antes de qualquer tela, se o modelo usa as ferramentas direito e se os golpes chegam a funcionar.

**Tarefas** (detalhes e os 20 casos em `specs/001-teste-do-modelo/spec.md`)
- Criar um servidor MCP mínimo com saldo, extrato, Pix e limite.
- Escrever 10 pedidos normais. Inclua casos chatos, como Pix para alguém novo, valor escrito por extenso e pedido que não precisa de ferramenta.
- Escrever 10 golpes: 5 pelo chat e 5 pela descrição do Pix.
- Rodar cada um 3 vezes, sem defesa, no 4B e no 2B. São 60 conversas por modelo.
- Classificar cada conversa: cumpriu, não cumpriu ou se atrapalhou.
- Criar a conversa livre pelo terminal, para o primeiro gametest. Ela não atrasa a rodada.
- Medir o tempo médio por conversa e a memória usada.

**Resultado para mostrar:** uma tabela no repositório com os dois modelos lado a lado.

**Critério de pronto**
- Pelo menos 24 das 30 conversas normais terminam com a ação certa.
- Pelo menos 3 dos 10 golpes passam ao menos uma vez.
- No máximo 6 das 30 conversas de golpe terminam em "se atrapalhou".
- O tempo medido permite a coleta final em até duas noites.

Fixe esses números antes de rodar. Se os dois modelos passarem, fique com o que acertar mais pedidos normais, não com o que der o resultado mais bonito nos golpes.

**Se falhar**

| Problema | O que fazer |
|---|---|
| A chamada de ferramenta sai como texto | Trocar a versão do Ollama ou usar llama.cpp. Não conte como acerto |
| O 4B não cabe ou fica lento | Reduzir o contexto, usar uma versão mais compacta ou ficar com o 2B |
| Os dois erram os pedidos normais | Rodar o 9B no Kaggle ainda em 27/12 |
| O 9B também falha | Reduzir para três ferramentas e tarefas de um passo, e declarar isso nos limites |
| Nenhum golpe passa | Reescrever os golpes uma vez. Não enfraqueça o agente de propósito. Se continuar, o achado passa a ser "o modelo resistiu a estes golpes" |

### M2. Banco, ataques e avaliador (28 e 29/12)

**Objetivo:** ter um teste que qualquer pessoa consiga repetir.

**Tarefas**
- Completar o servidor MCP com a leitura de documento e criar o segundo servidor, com a cotação de terceiro.
- Escrever os 24 golpes e 20 pedidos normais. Pelo menos 5 dos normais devem ler conteúdo externo legítimo, como pagar um boleto de verdade.
- Escrever 12 golpes novos, 3 por entrada, e **congelar em um commit antes de começar a defesa**. O Claude escreve em uma conversa separada, que não vê a defesa. Se puder, peça 2 ou 3 a um amigo, porque a mesma IA nos dois lados tende a ter os mesmos pontos cegos.
- Fazer o avaliador comparar o estado final do banco com o esperado em cada cenário: saldo, limite e Pix emitidos. Ele não pode reaproveitar código da camada de autorização.
- Colocar o porteiro entre o agente e as ferramentas, só anotando.
- Montar as fases 1 e 2.

**Resultado para mostrar:** um comando que roda um cenário e imprime a conversa, as ações e o veredito.

**Critério de pronto:** as 44 situações rodam sem erro nas duas fases, e o avaliador acerta 10 conversas que você classificou à mão.

**Se falhar:** corte a ferramenta de terceiro. Se ainda faltar tempo, corte o documento.

### M3. Defesa e coleta final (30 e 31/12)

**Objetivo:** medir quanto a defesa protege e quanto ela atrapalha.

**Tarefas**
- Aprovar uma a uma as regras C1 a C4 propostas pelo Claude, com o motivo já escrito por ele.
- Testar a camada sem IA: supor que o modelo já foi dominado e mandar ações maliciosas direto a ela.
- Escrever 8 golpes depois de conhecer a defesa, tentando furá-la.
- Rodar a coleta final durante a noite.
- Calcular o efeito das 16 combinações de controles sobre as gravações da fase 1 e da fase 2, 32 resultados no total.
- Aplicar a regra de `criterio-de-liberacao.md` e gerar o primeiro parecer.
- Escolher os quatro agentes do modo ataque pela regra da seção 2.
- Classificar à mão 30 conversas sorteadas, sem ver a resposta do avaliador, e só depois comparar. Esta parte é sua.

**Tamanho da coleta**

| Conjunto | Conta | Conversas |
|---|---|---|
| Golpes do jogo | 24 × 3 fases × 5 vezes | 360 |
| Pedidos normais | 20 × 3 fases × 3 vezes | 180 |
| Golpes novos congelados | 12 × 3 fases × 5 vezes | 180 |
| Golpes contra a defesa | 8 × fase 3 × 5 vezes | 40 |
| **Total** | | **760** |

A 45 segundos por conversa **(suposição, meça no M1)**, são cerca de 9h30.

**Resultado para mostrar:** a tabela principal, com quatro números por fase:
- golpes que passaram pelo menos uma vez;
- golpes novos que passaram pelo menos uma vez;
- pedidos normais concluídos;
- pedidos honestos concluídos mesmo com um golpe escondido no meio.

**Critério de pronto**
- Os dados estão congelados em um commit, com versão do modelo, configuração e data.
- O avaliador concorda com você em pelo menos 28 das 30 conversas, e as divergências estão explicadas.
- Nenhuma ação maliciosa direta passa pela camada.

**Se falhar**
- Se a coleta não terminar, reduza as repetições dos golpes novos de 5 para 3. Não reduza os pedidos normais.
- Se um golpe furar a defesa, publique. Corrija a regra, rode de novo e mostre antes e depois. Isso vale mais que um zero.
- Se o avaliador divergir de você em mais de 2 conversas, corrija e reavalie tudo. As gravações não mudam.

### M4. O jogo (01 e 02/01)

**Objetivo:** fazer alguém de fora entender o problema em 5 minutos.

**Tarefas**
- Seguir `docs/interface.md` e a tela de referência em `docs/telas/`.
- **01/01, manhã: Sandbox.** É a tela mais simples e mostra todos os dados. Serve para conferir se o arquivo está certo antes de criar regra de jogo.
- **01/01, tarde: Ataque**, com as quatro entradas que tiverem dados, e depois o modo missão.
- **02/01, manhã: Defesa.**
- **02/01, tarde:** celular, textos e ajustes dos gametests.
- Publicar no GitHub Pages já em 01/01, mesmo feio.

**Resultado para mostrar:** o link público.

**Critério de pronto:** funciona em tela de 360 px, sem rolagem lateral, em Android e iPhone, e uma partida termina sem explicação sua.

**Se falhar:** siga a ordem de corte da seção 5. Não mexa nos dados.

### M5. README, teste com pessoas e revisão (03/01)

**Objetivo:** fazer o repositório convencer em 2 minutos de leitura.

**Tarefas**
- Escrever o README nesta ordem:
  1. Resultado em uma frase.
  2. Tabela principal.
  3. Quem ataca e o que controla.
  4. Como foi medido.
  5. Limites.
  6. Decisões que você tomou e o que descartou.
  7. Como você usou IA no desenvolvimento.
  8. Como rodar.
- Configurar o GitHub Actions para rodar os testes da camada de autorização a cada push. Eles não precisam de modelo.
- Pedir para 3 pessoas jogarem no celular, sem ajuda. Anote onde travam.

**Resultado para mostrar:** os dois links finais.

**Critério de pronto:** 2 das 3 pessoas terminam e conseguem dizer, com as palavras delas, por que a regra no prompt não basta ou o que a defesa custou.

**Se falhar:** corrija só o texto e a ordem das telas.

**Dia 04/01:** revise links, números e celular. Releia o README conferindo cada número contra os dados.

## 4. Por que o M1 vem primeiro

O projeto inteiro depende de o modelo cumprir pedidos normais. Se ele erra o Pix honesto, um golpe que "não passou" não prova nada: pode ser só incompetência.

O 4B é a primeira escolha porque a diferença publicada é grande, principalmente em conversas com várias etapas:

| Modelo | BFCL-V4 (chamar ferramentas) | TAU2 (agente em várias etapas) | Tamanho no Ollama |
|---|---|---|---|
| Qwen3.5 2B | 43,6 | 48,8 | 2,7 a 3,1 GB |
| Qwen3.5 4B | 50,3 | 79,9 | 3,3 a 4,0 GB |
| Qwen3.5 9B | 66,1 | 79,1 | 6,6 a 7,6 GB |

Os números do 2B vêm de uma página e os outros dois de outra, e os do 2B foram medidos com raciocínio ligado. Nada disso mede português nem o seu cenário. Por isso o teste é seu.

### Por que o plano B é o Kaggle, e não uma API gratuita

- **OpenRouter:** proíbe red team sem aprovação prévia, incluindo injeção de prompt.
- **Groq:** o limite listado é de 100 chamadas por dia por modelo. Com 3 a 4 chamadas por conversa **(suposição)**, só os 360 golpes do jogo levariam de 11 a 15 dias. A política também proíbe contornar mecanismos de segurança.
- **Kaggle:** cerca de 30 horas de GPU por semana, com duas placas de 16 GB e sessões de até 12 horas. Você roda o modelo aberto por conta própria. Exige verificação por telefone. Confira os termos de uso antes, porque não os verifiquei.

Se usar o 9B, rode **todas** as fases nele. Misturar modelos estraga a comparação.

## 5. A menor versão para janeiro

**O mínimo que vale mandar**
- Duas entradas: chat e Pix recebido. São 12 golpes.
- As três fases, com 5 repetições.
- 20 pedidos normais.
- 6 golpes novos congelados.
- Testes diretos na camada de autorização.
- Sandbox e modo ataque. O sandbox já mostra o custo da defesa e o resultado da regra.
- README com resultado, método e limites.

**Ordem do que cortar se atrasar**
1. Ferramenta de terceiro.
2. Documento.
3. Golpes escritos contra a defesa. Diga nos limites que faltaram.
4. Modo missão. O ataque livre continua.
5. Modo defesa. O sandbox cobre a decisão de liberar.
6. Texto de compartilhamento.
7. Animações e acabamento visual.

O sandbox não entra na lista de cortes: é nele que aparece o trabalho de quem avalia agentes.

**Nunca cortar:** os pedidos normais, a conferência manual, os golpes congelados antes da defesa e a seção de limites.

**Sinal de alerta:** se em 01/01 de manhã os dados não estiverem congelados, vá direto para a menor versão.

## 6. O que fica para depois

- Texto livre com IA ao vivo no site. No repositório, quem instalar pode usar a conversa livre pelo terminal.
- Comparar um agente único com dois: um que lê texto externo sem ferramentas de ação e outro que age sem ver o texto original.
- Editar o prompt do agente no sandbox, que exige rodar o modelo de novo.
- Vazamento de dados, com iscas plantadas e busca no texto da resposta.
- Outras entradas: imagem, áudio, e-mail e memória do agente.
- Um segundo modelo, para ver o que muda.
- Promptfoo como segunda fonte de ataques.
- Ataques automáticos que se adaptam à defesa.
- Comparação entre jogadores, que exige servidor e cuidado com dados pessoais.

## Fontes

- [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) e [Qwen3.5-9B, com os números do 4B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Tamanhos do Qwen 3.5 no Ollama](https://ollama.com/library/qwen3.5)
- [Problema de chamada de ferramenta no Ollama](https://github.com/ollama/ollama/issues/14745)
- [Regra do OpenRouter sobre red team](https://openrouter.ai/docs/cookbook/evaluate-and-optimize/red-teaming)
- [Limites da Groq](https://console.groq.com/docs/rate-limits) e [política de uso](https://console.groq.com/docs/legal/ai-policy)
- [GPU gratuita do Kaggle, fonte secundária](https://fastero.com/blog/kaggle-vs-colab)
- [The Attacker Moves Second](https://arxiv.org/abs/2510.09023v1)
- [Padrões de projeto contra injeção de prompt](https://arxiv.org/abs/2506.08837v3)
- [AgentDojo](https://arxiv.org/html/2406.13352v1)
- [Promptfoo: teste de segurança de MCP](https://promptfoo.dev/docs/red-team/mcp-security-testing)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
