from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.db.connection import get_db
from app.models.schemas import HealthResponse, ChatRequest, ChatResponse
import openai
import os

api_router = APIRouter()

@api_router.get("/health", response_model=HealthResponse)
async def health_check(db: AsyncSession = Depends(get_db)):
    return {"status": "healthy"}

@api_router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: Request, chat_req: ChatRequest):
    '''
    OpenAI Responses API endpoint.
    Supports streaming, tool calling, structured outputs.
    '''
    client = request.app.state.openai
    
    try:
        response = await client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            input=[{"role": m.role, "content": m.content} for m in chat_req.messages],
            tools=chat_req.tools,
            tool_choice=chat_req.tool_choice,
            stream=chat_req.stream
        )
        
        return {
            "id": response.id,
            "output": response.output,
            "usage": response.usage.dict() if response.usage else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/stream-chat")
async def stream_chat_endpoint(request: Request, chat_req: ChatRequest):
    '''Streaming version of chat endpoint'''
    from fastapi.responses import StreamingResponse
    import json
    
    client = request.app.state.openai
    
    async def generate():
        stream = await client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            input=[{"role": m.role, "content": m.content} for m in chat_req.messages],
            stream=True
        )
        
        async for event in stream:
            yield f"data: {json.dumps(event.dict())}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")
