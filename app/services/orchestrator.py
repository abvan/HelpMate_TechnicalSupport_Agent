from typing import Any


class SupportOrchestrator:
    """Placeholder orchestrator for the future LangGraph-based workflow."""

    async def handle_message(self, message: str, user_id: str | None = None) -> dict[str, Any]:
        # TODO: replace with LangGraph orchestration once GenAI is enabled.
        if not message.strip():
            raise ValueError("Message cannot be empty")

        return {
            "reply": (
                f"Thanks for reaching out. I have received your request: {message}. "
                "The backend is ready for integration with a knowledge base and multiagent workflow."
            ),
            "source": "agent_orchestrator",
            "user_id": user_id,
        }
