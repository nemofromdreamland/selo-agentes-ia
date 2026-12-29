# SELO: Segurança, Evidências e Liberação Operacional

Teste de segurança de um agente bancário de IA e um jogo em que a pessoa tenta enganar essa IA. Banco fictício, dados falsos.
Responda em português, com palavras simples. O dono precisa saber explicar cada decisão sem consultar o código.

O projeto usa o Spec Kit. As regras estão em `.specify/memory/constitution.md`.

## Estado em 29/12/2026
- **M1** concluído. **M2** com spec, plano e prompt aprovados, sem código.
- **Próxima entrega:** o código do M2, sem rodada.
- **À espera:** autorização por escrito da Cloudflare, até 04/01. Sem ela, não envie nenhuma mensagem ao Workers AI, nem de teste. Com ela, vem o teste rápido dos modelos. A rodada do M2 só começa depois da escolha do modelo.

## O jogo
- **Ao vivo** (principal, à espera da autorização): a pessoa escreve livremente para a IA.
- **Sandbox:** mostra a avaliação.
- **Ataque:** gravações. É o plano B do Ao vivo.

**Regra de separação:** partida do público nunca entra em `dados/`, no parecer nem no README. Jogo ao vivo e avaliação usam o mesmo modelo, prompt, ferramentas e regras.

## Onde está cada coisa
- `specs/NNN-nome/`: spec, plano e tarefas de cada entrega.
- `docs/roadmap.md`: marcos, datas e ordem de corte.
- `docs/arquitetura.md`: peças, formatos e limites entre elas.
- `docs/criterio-de-liberacao.md`: regra que aprova ou reprova o agente.
- `docs/interface.md`: decisões de tela, usadas no M4.
- `docs/decisoes.md`: decisões e motivos.

Leia só o que a tarefa pede. `privado/` fica fora do Git: nunca copie nada de lá para outro arquivo.

## Comandos
- Instalar: `uv sync`
- Testes sem modelo: `uv run pytest`
- Um teste: `uv run pytest caminho/do/teste.py -k nome`
- Estilo: `uv run ruff check .` e `uv run ruff format .`
