from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.chat import MessageRequest, MessageResponse
from app.services.orchestrator import SupportOrchestrator

router = APIRouter(prefix="/chat", tags=["chat"])
orchestrator = SupportOrchestrator()


async def get_current_user() -> str:
    """POC-level auth placeholder. Replace with real auth later."""
    return "demo-user"


@router.post("/message", response_model=MessageResponse, status_code=status.HTTP_200_OK)
async def send_message(
    payload: MessageRequest,
    user_id: str = Depends(get_current_user),
) -> MessageResponse:
    
    try:
        result = await orchestrator.handle_message(payload.message, user_id=user_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
 
    return MessageResponse(
        conversation_id=payload.conversation_id or "conv-default",
        reply=result["reply"],
        status="success",
        source=result["source"],
    )

# @router.get("/health")
# async def health_check() -> dict[str, str]:
#     return {"status": "ok", "service": settings.app_name}