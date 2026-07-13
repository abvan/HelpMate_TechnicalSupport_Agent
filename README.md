# HelpMate Technical Support Backend

This starter project provides a production-style FastAPI backend scaffold for a technical support multiagent system.

## Features
- FastAPI application with health check endpoint
- Chat/message route for backend orchestration
- POC-level authentication placeholder
- Structured app layout for future LangGraph integration
- CORS enabled for frontend integration

## Run locally

1. Install dependencies:
   ```bash
   pip install -e .
   ```

2. Start the server:
   ```bash
   python main.py
   ```

3. Open the API docs:
   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

## Example request

```bash
curl -X POST "http://127.0.0.1:8000/api/chat/message" \
  -H "Content-Type: application/json" \
  -d '{"message":"My laptop is not charging"}'
```
