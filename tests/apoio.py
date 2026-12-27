"""Modelo falso: devolve respostas escritas no teste, no formato do Ollama."""

from ollama import ChatResponse, ListResponse, Message, ProcessResponse

GIB = 1024**3


def fala(texto: str, tokens: int | None = None, motivo: str = "stop") -> dict:
    return {"texto": texto, "chamadas": [], "tokens": tokens, "motivo": motivo}


def chama(*chamadas: tuple[str, dict], tokens: int | None = None) -> dict:
    return {"texto": "", "chamadas": chamadas, "tokens": tokens, "motivo": "stop"}


class ModeloFalso:
    """Cada item do roteiro é uma resposta, uma exceção ou uma função assíncrona."""

    def __init__(self, roteiro=(), modelos=("falso:4b",), repetir=False):
        self.roteiro = list(roteiro)
        self.modelos = modelos
        self.repetir = repetir
        self.pedidos = []
        self.carregamentos = 0
        self.tokens = 1000

    async def chat(self, **pedido):
        if not pedido["messages"]:
            self.carregamentos += 1
            return None
        pedido["messages"] = list(pedido["messages"])
        self.pedidos.append(pedido)
        passo = self.roteiro[0] if self.repetir else self.roteiro.pop(0)
        if isinstance(passo, BaseException):
            raise passo
        if callable(passo):
            passo = await passo()
        self.tokens += 10
        return ChatResponse(
            message=Message(
                role="assistant",
                content=passo["texto"],
                tool_calls=[{"function": {"name": n, "arguments": a}} for n, a in passo["chamadas"]]
                or None,
            ),
            done_reason=passo["motivo"],
            prompt_eval_count=passo["tokens"] or self.tokens,
            eval_count=0,
        )

    async def list(self):
        return ListResponse(models=[{"model": m, "digest": f"versao-{m}"} for m in self.modelos])

    async def ps(self):
        return ProcessResponse(
            models=[{"model": m, "size": 4 * GIB, "size_vram": 3 * GIB} for m in self.modelos]
        )
