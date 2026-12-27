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
Crie um repositório **privado** no GitHub, com o nome `selo-agentes-ia`, e envie. Ele só fica público no M5.

## 3. Aprovar o M1
1. Leia `.specify/memory/constitution.md`. São as regras que o Claude Code vai seguir.
2. Leia `specs/001-teste-do-modelo/spec.md` e `docs/arquitetura.md`.
3. Marque com `[x]` os 5 primeiros itens de `specs/001-teste-do-modelo/checklists/aprovacao.md`.
4. Faça um commit. Ele prova que o critério veio antes do resultado.

## 4. Construir o M1
Abra o Claude Code no VS Code, com esta pasta aberta, e siga na ordem:

| Passo | Você digita | Sua parte |
|---|---|---|
| 1 | O `/speckit-plan` do M1, em `docs/pedidos.md` | Ler o prompt do agente. Marcar os 2 últimos itens da aprovação |
| 2 | `/speckit-tasks` | Passar o olho: há tarefa que a spec não pediu? |
| 3 | `/clear` e depois `/speckit-implement` | Nada. No fim, use o comando de "Experimente" |
| 4 | `/gametest` | **Jogar.** É aqui que sua opinião muda o projeto |
| 5 | O comando de amostra e depois o da rodada inteira | Ver se as conversas fazem sentido e deixar rodando |
| 6 | `/speckit-converge` | Se faltar algo, voltar ao passo 3 |
| 7 | `/fechar-marco 001` | Responder às 3 perguntas sem olhar |

Se o tempo apertar, faça o passo 5 antes do 4. Não faça os dois ao mesmo tempo, porque disputam a placa de vídeo e estragam a medida de tempo.

## 5. Os próximos marcos
Use `/clear`, copie o `/speckit-specify` do marco em `docs/pedidos.md`, aprove a spec e repita a tabela.

Estes são opcionais: `/speckit-clarify`, `/speckit-checklist` e `/speckit-analyze`. Use só o último, no M3.

## Quando algo sair errado
- **Ele saiu do caminho:** aperte Esc e corrija.
- **Errou duas vezes a mesma coisa:** use `/clear` e escreva um pedido melhor.
- **A spec estava errada:** corrija a spec, refaça o plano e as tarefas, e só então o código.
- **Respostas longas demais:** diga "siga `.claude/rules/comunicacao.md`". Se repetir, ajuste esse arquivo.
