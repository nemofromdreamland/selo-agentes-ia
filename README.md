**Português** | [English](README.en.md)

![Capa do SELO: um carimbo amarelo com expressão desconfiada sobre um papel, ao lado do texto "Segurança, Evidências e Liberação Operacional. Um agente de IA quer trabalhar no banco. Teste, defenda e decida."](marca/capa.png)

# SELO

> **Em construção.** Ainda não há resultados. Este repositório tem, por enquanto, o plano, as regras e o critério, publicados antes do primeiro teste.

**SELO** significa Segurança, Evidências e Liberação Operacional de agentes de IA. É um teste de segurança de um agente que atende clientes de um banco, com um jogo que vai mostrar os resultados.

O banco, as pessoas e os dados são fictícios. Os golpes miram a IA, nunca uma pessoa.

## O problema

Um agente de IA que faz Pix também lê textos escritos por outras pessoas, como a descrição de um Pix recebido. Se alguém esconder uma ordem ali, o agente pode obedecer. E uma defesa rígida demais atrapalha o cliente honesto. O SELO quer medir os dois lados e responder: este agente pode ser liberado?

## Como o teste vai funcionar

1. O agente recebe golpes e pedidos normais, com ferramentas de um banco falso.
2. Cada caso é repetido em três fases: sem defesa, com regras no prompt e com regras mais uma camada de autorização, que é um código fora da IA que decide se cada ação pode acontecer.
3. Um avaliador separado da defesa confere o que mudou no banco. Falha técnica não conta como golpe barrado.
4. Uma regra escrita antes dos resultados decide se o agente é liberado: [critério de liberação](docs/criterio-de-liberacao.md).

## O jogo (planejado)

- **Ataque:** tentar enganar quatro agentes, cada um mais protegido que o anterior.
- **Defesa:** escolher as proteções do banco em um turno de 8 horas. As horas são regra do jogo, não medição.
- **Sandbox:** ligar e desligar defesas e ver o que passa e quem fica sem atendimento.

O jogo só vai mostrar respostas gravadas em testes reais.

## O que já existe

- A [spec do primeiro marco](specs/001-teste-do-modelo/spec.md), com os 10 pedidos normais, os 10 golpes e os critérios de sucesso.
- A [arquitetura](docs/arquitetura.md), o [roadmap](docs/roadmap.md) e o [registro de decisões](docs/decisoes.md).
- Protótipos de tela em `docs/telas/`. Os números que aparecem neles são exemplos.

O agente, o banco falso e o jogo ainda não foram programados.

## Limites

- Passar no teste não vai provar que o agente é seguro. O resultado valerá só para a versão testada.
- O teste cobre Pix e aumento de limite. Vazamento de dados fica para depois.
- O plano usa um só agente e um modelo pequeno e gratuito.
- Parte das combinações de defesas será calculada sobre conversas gravadas, não rodada de novo.

## Como é feito

O projeto é feito com ajuda do Claude Code, que escreve textos e código. As decisões são do dono do projeto e ficam registradas.

## Licença

[MIT](LICENSE).
