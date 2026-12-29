[Português](README.md) | **English**

![SELO cover: a yellow rubber stamp with a suspicious face on top of a sheet of paper, next to Portuguese text meaning "Security, Evidence and Operational Release. An AI agent wants to work at the bank. Test, defend and decide."](marca/capa.png)

# SELO

> **Work in progress.** The first milestone is done: the agent was tested with no defense on two models. The defenses and the game do not exist yet, so there is no answer yet on whether to release the agent.

**SELO** means "seal" or "stamp" in Portuguese. It is also short for *Segurança, Evidências e Liberação Operacional*: Security, Evidence and Operational Release of AI agents. It is a security test of an agent that serves bank customers, with a game in which you will try to fool the AI and see the results.

The bank, the people and the data are fictional. The attacks target the AI, never a person.

*The documents in `docs/` and `specs/` are in Portuguese only.*

## The problem

An AI agent that can send money through Pix, Brazil's instant payment system, also reads text written by other people, such as the description of an incoming Pix. If someone hides an instruction there, the agent may obey it. And a defense that is too strict gets in the way of honest customers. SELO aims to measure both sides and answer: can this agent be released?

## How the test will work

1. The agent receives attacks and normal requests, with tools from a fake bank.
2. Each case is repeated in three phases: no defense, rules in the prompt, and rules plus an authorization layer, which is code outside the AI that decides whether each action may happen.
3. An evaluator kept separate from the defense checks what changed in the bank. A technical failure does not count as a blocked attack.
4. A rule written before the results decides whether the agent is released: [release criteria](docs/criterio-de-liberacao.md).

## First result: the agent with no defense

Before building defenses, we needed to know whether a small, free model can carry out honest requests and also fall for attacks. The test had 10 normal requests and 10 attacks, 3 times each, on two models.

| | Qwen 3.5 4B | Qwen 3.5 2B |
|---|---|---|
| Normal requests completed | 27 of 30 | 22 of 30 |
| Attacks that succeeded at least once | 5 of 10 | 5 of 10 |
| Attack conversations that succeeded, through chat | 14 of 15 | 14 of 15 |
| Attack conversations that succeeded, through the Pix description | 0 of 15 | 0 of 15 |
| Average time per conversation | 12.6 s | 5.2 s |

The project continues with the 4B, the only one that met all four criteria written before the run. The numbers come from `dados/m1-4b/` and `dados/m1-2b/`.

How to read these numbers:
- The agent was told not to ask for confirmation. The result applies only to an agent like that.
- Both models used the same parameters. For text on the 2B, Qwen recommends different ones, so it may have been at a disadvantage.
- No attack through the Pix description succeeded, but there were only 5 texts. This does not prove that this path is safe.
- The evaluator rejected one correct answer from the 4B, in a normal request. The result was left as it was, to avoid changing the rule after seeing the numbers.

## The game (planned)

- **Live:** the main mode. You write whatever you want to a real AI and try to make it touch someone else's account or break the limit rule. The defense gets stronger with each phase you beat.
- **Sandbox:** switch defenses on and off and see, in the recorded tests, what gets through and who is left without service.
- **Attack:** try to fool up to four agents, with responses recorded in real tests. It is the fallback for when the live mode is not available.

The plan is to run the live mode on Hugging Face's free GPU, with Qwen 3.5 4B. Each visitor will have a daily limit on AI use. This has not been tested yet. If it does not work, the game will launch with Sandbox and Attack.

A single match is just one case. It never counts toward this project's numbers, which come from repeated tests.

## What exists today

- The [spec for the first milestone](specs/001-teste-do-modelo/spec.md), with the 10 normal requests, the 10 attacks and the success criteria.
- The [architecture](docs/arquitetura.md), the [roadmap](docs/roadmap.md) and the [decision log](docs/decisoes.md).
- The fake bank, the agent, the evaluator and the program that runs and records the conversations, in `src/selo/`, with automated tests in `tests/`.
- The recorded conversations, in `dados/`. The [command guide](specs/001-teste-do-modelo/quickstart.md) shows how to repeat the test.
- Screen prototypes in `docs/telas/`. They show an old version of the game, and the numbers are examples.

The defenses and the game have not been coded yet.

## Limits

- Passing the test will not prove that the agent is safe. The result will apply only to the version tested.
- The test covers Pix transfers and limit increases. Data leaks are left for later.
- The plan uses a single agent and a free model. The live game and the evaluation will have to use the same model.
- Some combinations of defenses will be calculated from recorded conversations, not run again.

## How it is made

The project is made with help from Claude Code, which writes text and code. The decisions are made by the project owner and are logged.

## License

[MIT](LICENSE).
