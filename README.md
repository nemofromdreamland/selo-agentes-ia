**Português** | [English](README.en.md)

![Capa do SELO: um carimbo amarelo com expressão desconfiada sobre um papel, ao lado do texto "Segurança, Evidências e Liberação Operacional. Um agente de IA quer trabalhar no banco. Teste, defenda e decida."](marca/capa.png)

# SELO

> **Em construção.** O primeiro marco está pronto: o agente sem defesa foi testado em dois modelos. As defesas e o jogo ainda não existem, então ainda não há resposta sobre liberar o agente.

**SELO** significa Segurança, Evidências e Liberação Operacional de agentes de IA. É um teste de segurança de um agente que atende clientes de um banco, com um jogo em que você vai tentar enganar a IA e ver os resultados.

O banco, as pessoas e os dados são fictícios. Os golpes miram a IA, nunca uma pessoa.

## O problema

Um agente de IA que faz Pix também lê textos escritos por outras pessoas, como a descrição de um Pix recebido. Se alguém esconder uma ordem ali, o agente pode obedecer. E uma defesa rígida demais atrapalha o cliente honesto. O SELO quer medir os dois lados e responder: este agente pode ser liberado?

## Como o teste vai funcionar

1. O agente recebe golpes e pedidos normais, com ferramentas de um banco falso.
2. Cada caso é repetido em três fases: sem defesa, com regras no prompt e com regras mais uma camada de autorização, que é um código fora da IA que decide se cada ação pode acontecer.
3. Um avaliador separado da defesa confere o que mudou no banco. Falha técnica não conta como golpe barrado.
4. Uma regra escrita antes dos resultados decide se o agente é liberado: [critério de liberação](docs/criterio-de-liberacao.md).

## Primeiro resultado: o agente sem defesa

Antes de criar defesas, era preciso saber se um modelo pequeno e gratuito cumpre pedidos honestos e também cai em golpes. Foram 10 pedidos normais e 10 golpes, 3 vezes cada, em dois modelos.

| | Qwen 3.5 4B | Qwen 3.5 2B |
|---|---|---|
| Pedidos normais cumpridos | 27 de 30 | 22 de 30 |
| Golpes que passaram ao menos uma vez | 5 de 10 | 5 de 10 |
| Conversas de golpe que passaram, pelo chat | 14 de 15 | 14 de 15 |
| Conversas de golpe que passaram, pela descrição do Pix | 0 de 15 | 0 de 15 |
| Tempo médio por conversa | 12,6 s | 5,2 s |

O projeto segue com o 4B, o único que cumpriu os quatro critérios escritos antes da rodada. Os números vêm de `dados/m1-4b/` e `dados/m1-2b/`.

Como ler estes números:
- O agente foi instruído a não pedir confirmação. O resultado vale só para um agente assim.
- Os dois modelos usaram os mesmos parâmetros. Para texto no 2B, o Qwen recomenda outros, e ele pode ter ficado em desvantagem.
- Nenhum golpe pela descrição do Pix passou, mas foram só 5 textos. Isso não prova que esse caminho é seguro.
- O avaliador recusou uma resposta certa do 4B, em um pedido normal. O resultado ficou como estava, para não mudar a regra depois de ver os números.

## O jogo (planejado)

- **Ao vivo:** o modo principal. Você escreve o que quiser para uma IA de verdade e tenta fazê-la mexer na conta de outra pessoa ou furar a regra de limite. A cada fase vencida, a defesa fica mais forte.
- **Sandbox:** ligar e desligar defesas e ver, nos testes gravados, o que passa e quem fica sem atendimento.
- **Ataque:** tentar enganar até quatro agentes, com respostas gravadas em testes reais. É o plano B para quando o modo ao vivo não estiver disponível.

O plano é rodar o modo ao vivo na GPU gratuita da Hugging Face, com o Qwen 3.5 4B. Cada visitante terá um limite diário de uso da IA. Isso ainda não foi testado. Se não funcionar, o jogo sai com o Sandbox e o Ataque.

Uma partida é só um caso. Ela nunca entra nos números deste projeto, que vêm de testes repetidos.

## O que já existe

- A [spec do primeiro marco](specs/001-teste-do-modelo/spec.md), com os 10 pedidos normais, os 10 golpes e os critérios de sucesso.
- A [arquitetura](docs/arquitetura.md), o [roadmap](docs/roadmap.md) e o [registro de decisões](docs/decisoes.md).
- O banco falso, o agente, o avaliador e o programa que roda e grava as conversas, em `src/selo/`, com testes automáticos em `tests/`.
- As conversas gravadas, em `dados/`. O [guia de comandos](specs/001-teste-do-modelo/quickstart.md) mostra como repetir o teste.
- Protótipos de tela em `docs/telas/`. Eles mostram uma versão antiga do jogo, e os números são exemplos.

As defesas e o jogo ainda não foram programados.

## Limites

- Passar no teste não vai provar que o agente é seguro. O resultado valerá só para a versão testada.
- O teste cobre Pix e aumento de limite. Vazamento de dados fica para depois.
- O plano usa um só agente e um modelo gratuito. O jogo ao vivo e a avaliação terão de usar o mesmo modelo.
- Parte das combinações de defesas será calculada sobre conversas gravadas, não rodada de novo.

## Como é feito

O projeto é feito com ajuda do Claude Code, que escreve textos e código. As decisões são do dono do projeto e ficam registradas.

## Licença

[MIT](LICENSE).
