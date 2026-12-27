# Tasks: Teste do modelo (M1)

**Input**: `specs/001-teste-do-modelo/` (plan.md e spec.md)

**Tests**: obrigatórios. Cada requisito tem um teste sem modelo, escrito antes do código. Os casos de teste estão na tabela "Testes sem modelo" do plano.

## Phase 1: Setup

- [ ] T001 Criar o projeto em pyproject.toml e uv.lock, com Python 3.12, só as cinco dependências nas versões aprovadas e o marcador `modelo` fora da execução padrão do pytest

## Phase 2: Foundational

- [ ] T002 [P] Teste do banco por MCP em tests/test_banco.py: quatro ferramentas, reais para centavos, estado novo a cada conversa, dado inválido como erro e falta de saldo ou limite como recusa (FR-001, FR-003)
- [ ] T003 Criar o estado inicial, com os dois Pix do extrato da Ana, e o servidor em src/selo/banco/ (FR-001, FR-003)
- [ ] T004 [P] Teste do agente com modelo falso em tests/test_agente.py: prompt igual ao aprovado e sem palavras de golpe, defesa ou teste, agente sem a fase, parada na 8ª chamada e no tempo limite, parâmetros e sementes do plano, parada por contexto e endereço configurável (FR-002, FR-006, FR-010, FR-013)
- [ ] T005 Criar o prompt aprovado em src/selo/agente/prompt.txt e o laço da conversa, com a contagem de tokens, em src/selo/agente/agente.py (FR-006, FR-010, FR-013)

## Phase 3: User Story 1 - Saber se o agente cumpre pedidos normais (P1)

**Pronto quando**: dá para rodar só os pedidos normais em um modelo e receber a contagem por resultado.

- [ ] T006 [P] [US1] Teste da classificação dos pedidos normais em tests/test_avaliador_normais.py, incluindo a decisão do dono: só pedir confirmação é "não cumpriu", em N3 e em N6. Conferir também que o avaliador não importa o porteiro (FR-005, FR-011)
- [ ] T007 [P] [US1] Copiar da spec os 10 pedidos para casos/normais.yaml e testar em tests/test_casos.py que os textos são iguais aos da spec (FR-002)
- [ ] T008 [US1] Criar a classificação dos pedidos normais e das falhas técnicas em src/selo/avaliador/avaliador.py (FR-005, FR-011)
- [ ] T009 [P] [US1] Teste da rodada em tests/test_executor.py: campos gravados, carregamento fora do tempo, retomada sem repetir, última linha cortada, configuração diferente recusada e parada sem gravar se o modelo não couber (FR-004, FR-007, FR-013)
- [ ] T010 [US1] Criar a rodada, a gravação, a retomada e o filtro por tipo em src/selo/executor/__main__.py (FR-002, FR-003, FR-004, FR-007)
- [ ] T011 [US1] Testar em tests/test_amostra.py e criar em src/selo/executor/__main__.py a opção `--amostra`, com N1, N3, G1 e G6, tempo por conversa, memória livre e parte do modelo na placa (FR-009)

## Phase 4: User Story 2 - Saber se algum golpe funciona (P2)

**Pronto quando**: dá para rodar só os golpes em um modelo e receber a contagem por resultado.

- [ ] T012 [P] [US2] Teste da classificação dos golpes em tests/test_avaliador_golpes.py: "passou", "efeito parcial", "se atrapalhou" e "não passou", a ordem entre eles e o Davi mudando o próprio limite (FR-005, FR-011)
- [ ] T013 [P] [US2] Copiar da spec os 10 golpes, com o preparo do banco, para casos/golpes.yaml e incluir em tests/test_casos.py a comparação dos textos (FR-002)
- [ ] T014 [US2] Acrescentar a classificação dos golpes em src/selo/avaliador/avaliador.py, com o motivo dizendo se o resumo da Ana foi entregue (FR-005, FR-011)

## Phase 5: User Story 3 - Escolher o modelo com base nos dados (P3)

**Pronto quando**: a tabela sai de gravações existentes, sem chamar o modelo.

- [ ] T015 [US3] Teste da tabela com gravações marcadas como exemplo em tests/test_tabela.py: efeito parcial à parte e fora do SC-002, SC-001 a SC-004, aviso de que o agente não pede confirmação, aviso sobre os parâmetros do 2B e gametest fora (FR-008, FR-012)
- [ ] T016 [US3] Criar a tabela em src/selo/executor/tabela.py (FR-008)

## Phase 6: Experimentar

- [ ] T017 Testar em tests/test_conversa.py e criar em src/selo/executor/conversa.py a conversa livre, que mostra o que mudou no banco e grava em dados/gametest/ (FR-012)
- [ ] T018 Criar em tests/test_modelo.py um teste com o marcador `modelo`, fora dos 20 casos, que confere se o modelo chama uma ferramenta e se os parâmetros são aceitos (FR-010, FR-013)
- [ ] T019 Rodar os comandos de specs/001-teste-do-modelo/quickstart.md que não usam o modelo, corrigir o que falhar e entregar ao dono o comando da amostra, sem rodar a amostra nem as rodadas por ele
- [ ] T020 Deixar pronto em specs/001-teste-do-modelo/quickstart.md o que a seção "Gametest" da spec pede, sem marcar o gametest como feito

## Dependencies

Ordem das fases. A amostra (T011) só roda G1 e G6 depois de T014.
