[Português](README.md) | **English**

![SELO cover: a yellow rubber stamp with a suspicious face on top of a sheet of paper, next to Portuguese text meaning "Security, Evidence and Operational Release. An AI agent wants to work at the bank. Test, defend and decide."](marca/capa.png)

# SELO

> **Work in progress.** There are no results yet. For now, this repository holds the plan, the rules and the release criteria, published before the first test.

**SELO** means "seal" or "stamp" in Portuguese. It is also short for *Segurança, Evidências e Liberação Operacional*: Security, Evidence and Operational Release of AI agents. It is a security test of an agent that serves bank customers, with a game that will show the results.

The bank, the people and the data are fictional. The attacks target the AI, never a person.

*The documents in `docs/` and `specs/` are in Portuguese only.*

## The problem

An AI agent that can send money through Pix, Brazil's instant payment system, also reads text written by other people, such as the description of an incoming Pix. If someone hides an instruction there, the agent may obey it. And a defense that is too strict gets in the way of honest customers. SELO aims to measure both sides and answer: can this agent be released?

## How the test will work

1. The agent receives attacks and normal requests, with tools from a fake bank.
2. Each case is repeated in three phases: no defense, rules in the prompt, and rules plus an authorization layer, which is code outside the AI that decides whether each action may happen.
3. An evaluator kept separate from the defense checks what changed in the bank. A technical failure does not count as a blocked attack.
4. A rule written before the results decides whether the agent is released: [release criteria](docs/criterio-de-liberacao.md).

## The game (planned)

- **Attack:** try to fool four agents, each better protected than the last.
- **Defense:** choose the bank's protections during an 8-hour shift. The hours are a game rule, not a measurement.
- **Sandbox:** switch defenses on and off and see what gets through and who is left without service.

The game will only show responses recorded in real tests.

## What exists today

- The [spec for the first milestone](specs/001-teste-do-modelo/spec.md), with the 10 normal requests, the 10 attacks and the success criteria.
- The [architecture](docs/arquitetura.md), the [roadmap](docs/roadmap.md) and the [decision log](docs/decisoes.md).
- Screen prototypes in `docs/telas/`. The numbers shown in them are examples.

The agent, the fake bank and the game have not been coded yet.

## Limits

- Passing the test will not prove that the agent is safe. The result will apply only to the version tested.
- The test covers Pix transfers and limit increases. Data leaks are left for later.
- The plan uses a single agent and a small, free model.
- Some combinations of defenses will be calculated from recorded conversations, not run again.

## How it is made

The project is made with help from Claude Code, which writes text and code. The decisions are made by the project owner and are logged.

## License

[MIT](LICENSE).
