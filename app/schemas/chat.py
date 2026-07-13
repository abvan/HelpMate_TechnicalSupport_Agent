from typing import Literal

from pydantic import BaseModel, Field


class MessageRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)
    conversation_id: str | None = None


class MessageResponse(BaseModel):
    conversation_id: str
    reply: str
    status: Literal["success", "error"] = "success"
    source: Literal["knowledge_base", "agent_orchestrator", "fallback"] = "agent_orchestrator"
