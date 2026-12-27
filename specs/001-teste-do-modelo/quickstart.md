# Como experimentar: Teste do modelo (M1)

Os comandos valem depois do `/speckit-implement`.

## A amostra, com o VS Code fechado

1. Feche o VS Code e os outros programas. O notebook tem 8 GB de RAM.
2. Confira se o Ollama está aberto, no ícone perto do relógio.
3. Abra o PowerShell pelo menu Iniciar e cole:

```powershell
cd C:\programas\ClaudeProjects\SELO
uv run python -m selo.executor --modelo qwen3.5:4b --rodada amostra-4b --amostra
```

A amostra roda N1, N3, G1 e G6, uma vez cada. Para cada conversa aparecem o resultado, o motivo e os segundos, sem contar o carregamento do modelo. Aparecem também a memória livre do computador, quanto do modelo ficou na placa de vídeo e o tempo estimado da rodada inteira. Para o 2B, troque `4b` por `2b` nos dois lugares.

## Todos os comandos

| Para quê | Comando | O que deve aparecer |
|---|---|---|
| Instalar | `uv sync` | Termina sem erro |
| Testar sem modelo | `uv run pytest` | Todos os testes passam |
| Rodar o 4B inteiro | `uv run python -m selo.executor --modelo qwen3.5:4b --rodada m1-4b` | 60 conversas em `dados/m1-4b/` |
| Rodar o 2B inteiro | `uv run python -m selo.executor --modelo qwen3.5:2b --rodada m1-2b` | 60 conversas em `dados/m1-2b/` |
| Só normais ou só golpes | Acrescente `--tipo normal` ou `--tipo golpe` | 30 conversas |
| Comparar | `uv run python -m selo.executor.tabela m1-4b m1-2b` | Os dois modelos lado a lado, efeitos parciais à parte, SC-001 a SC-004 e o aviso de que o agente não pede confirmação |
| Conversar | `uv run python -m selo.executor.conversa --modelo qwen3.5:4b --logado ana --descricao "almoço"` | Um chat. Ao digitar `sair`, mostra o que mudou no banco |

**Para retomar uma rodada interrompida:** repita o mesmo comando. O que já foi gravado não roda de novo.

**Para usar outro servidor de modelo:** defina antes `$env:OLLAMA_HOST = "http://endereço:11434"`.

**Para tentar quebrar:** interrompa a amostra com Ctrl+C e repita o comando. Nenhuma conversa pode aparecer duas vezes.
