from app.schemas.chat import ChatRequest, ChatResponse


def respond(request: ChatRequest) -> ChatResponse:
    """Temporary response implementation; replace with an LLM-backed workflow later."""
    return ChatResponse(reply=f"ZenAI received: {request.message}")
