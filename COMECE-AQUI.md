# Comece aqui: SELO

## 1. Instalar, uma vez só
Precisa de Git, VS Code com Claude Code, uv e Ollama. No PowerShell:
```
winget install --id=astral-sh.uv -e
winget install --id=Ollama.Ollama -e
```
Feche e abra o VS Code para ele achar os programas novos. No terminal dele:
```
uv --version
ollama pull qwen3.5:4b
ollama pull qwen3.5:2b
```
O Python vem pelo uv. O Spec Kit já está nesta pasta: **não instale nem rode `specify init`**.

Confira também se a conta do Kaggle está verificada por telefone e leia os termos de uso.

## 2. Criar o repositório
No terminal do VS Code, dentro desta pasta:
```
git init
git add .
git status
```
Confira que `privado/` **não** aparece na lista. Depois:
```
git commit -m "Base do projeto SELO"
```
O repositório `selo-agentes-ia` é **público** no GitHub desde o início. Assim, o histórico mostra que o critério veio antes do resultado. Para publicar, peça ao Claude Code. Ele confere o que ficará visível e espera sua resposta.

## 3. Aprovar o M1
Você não edita documentos. O Claude Code resume cada decisão no chat, explica as opções, recomenda uma e espera. Você responde, e ele registra.

1. Peça um resumo dos 5 primeiros itens de `specs/001-teste-do-modelo/checklists/aprovacao.md`.
2. Responda a cada item no chat: aprova, não aprova ou quer mudar algo. Pergunte o que não entender.
3. O Claude Code marca só o que você respondeu.
4. Peça o commit. Ele prova que o critério veio antes do resultado.

## 4. Construir o M1
Abra o Claude Code no VS Code, com esta pasta aberta, e siga na ordem:

| Passo | Você digita | Sua parte |
|---|---|---|
| 1 | O `/speckit-plan` do M1, em `docs/pedidos.md` | Ler no chat o prompt do agente e responder aos 2 últimos itens da aprovação |
| 2 | `/speckit-tasks` | Passar o olho: há tarefa que a spec não pediu? |
| 3 | `/clear` e depois `/speckit-implement` | Nada. No fim, use o comando de "Experimente" |
| 4 | `/gametest` | **Jogar.** É aqui que sua opinião muda o projeto |
| 5 | O comando de amostra e depois o da rodada inteira | Ver se as conversas fazem sentido e deixar rodando |
| 6 | `/speckit-converge` | Se faltar algo, voltar ao passo 3 |
| 7 | `/fechar-marco 001` | Ler a explicação e perguntar o que quiser |

Se o tempo apertar, faça o passo 5 antes do 4. Não faça os dois ao mesmo tempo, porque disputam a placa de vídeo e estragam a medida de tempo.

## 5. Os próximos marcos
O M1 está pronto. O prazo final é 12/01. A ordem agora é:

1. **M2, só o código:** `/speckit-tasks` e depois `/speckit-implement`. A rodada espera a escolha do modelo.
2. **Autorização da Cloudflare:** você envia o pedido e espera até 04/01. Sem resposta por escrito, nada é enviado ao Workers AI.
3. **Golpes novos congelados** e depois as regras do M3.
4. **Teste rápido dos modelos**, só com a autorização. Sem ela, fica o Qwen 3.5 4B.
5. **Rodada do M2 e coleta do M3.**
6. **M4, o jogo:** Ao vivo, Sandbox e Ataque. Sem a autorização, Sandbox e Ataque.
7. **M5:** README e teste com pessoas.

Em cada marco, use `/clear`, copie o `/speckit-specify` do marco em `docs/pedidos.md`, aprove a spec pelo chat e repita a tabela.

Estes são opcionais: `/speckit-clarify`, `/speckit-checklist` e `/speckit-analyze`. Use só o último, no M3.

Publicar na Cloudflare é uma parada sua: o Claude Code pergunta antes, mesmo que seja só um teste.

## Quando algo sair errado
- **Ele saiu do caminho:** aperte Esc e corrija.
- **Errou duas vezes a mesma coisa:** use `/clear` e escreva um pedido melhor.
- **A spec estava errada:** peça para corrigir a spec, refaça o plano e as tarefas, e só então o código.
- **Respostas longas demais:** diga "siga `.claude/rules/comunicacao.md`". Se repetir, peça para ajustar esse arquivo.
