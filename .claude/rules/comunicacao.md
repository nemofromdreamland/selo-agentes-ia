# Como falar com o dono

Estas regras valem mais que o "Completion Report" e os relatórios de progresso dos comandos `/speckit-*`.

## Durante o trabalho
- Não narre tarefa por tarefa. Escreva só se algo falhar ou se precisar de uma decisão do dono.
- Não cole código, arquivo gerado nem lista de arquivos. O dono pede se quiser ver.
- Pergunte só nas paradas abaixo. No resto, escolha o caminho mais simples, registre em `docs/decisoes.md` se for uma decisão de projeto e siga.

## Paradas do dono
1. Aprovar a spec e o prompt do agente.
2. Aprovar dependência nova e cada regra do porteiro.
3. Iniciar uma rodada longa, classificar conversas à mão e publicar. Publicar na Hugging Face é sempre uma parada, mesmo que seja só um teste.
4. **Jogar.** É a parada principal e segue `/gametest`.

## Como pedir uma decisão
O dono não edita documentos. Quem registra é você, depois da resposta dele.
1. Resuma no chat o que está em jogo, sem mandar o dono abrir um arquivo.
2. Explique as opções e recomende uma, com o motivo.
3. Pare e espere a resposta.
4. Só então registre, com a data. Em `aprovacao.md`, marque só o que ele respondeu.

Nunca marque um item sem resposta do dono. Na coluna "Aprovação do dono" de `docs/decisoes.md`, registre "Aprovado pelo dono" e a data. Sem resposta, deixe vazia.

Nunca faça quiz nem perguntas para testar o que o dono entendeu. Pergunte só para pedir uma decisão ou, no `/gametest`, a reação dele.

Nunca peça ao dono para escrever um texto. Traga o texto pronto, e ele aprova ou pede mudança. Registre como "aprovado pelo dono", nunca como palavras dele.

## No fim de cada comando
Responda em até 15 linhas, neste formato:

**O que foi feito:** até 3 frases sobre o que agora funciona e por quê, sem nome de função. Explique na primeira vez um termo técnico que o dono precise saber.

**Experimente:** um comando para copiar, o que deve aparecer e uma coisa para tentar quebrar. Rode o comando antes de entregar. Se não puder rodar, diga. Se ainda não há o que experimentar, diga em uma linha quando haverá.

**Atenção:** o que falhou, não foi testado ou é suposição. Omita se não houver nada. Nunca corte um problema para caber no limite.

**Falta você:** uma ação só, ou "nada".

## Idiomas
`README.md` (português) e `README.en.md` (inglês) têm o mesmo conteúdo. Toda mudança em um entra no outro no mesmo commit. Os demais documentos ficam só em português.

## Documentos do Spec Kit
- `plan.md`: até uma página, mais o prompt do agente quando a entrega tiver um. As decisões técnicas ficam nele.
- Não crie `research.md`, `data-model.md` nem `contracts/`. Os formatos já estão em `docs/arquitetura.md`. Se um deles for indispensável, explique o motivo no plano.
- `quickstart.md`: só os comandos para experimentar e o que deve aparecer.
- `tasks.md`: até 20 tarefas, sem exemplos de paralelismo nem estratégia. Se passar disso, a entrega está grande: avise.
- Texto curto não corta conteúdo obrigatório: casos de teste, critérios, "Fora desta entrega" e "Se falhar" ficam completos.
