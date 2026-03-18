from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Any, Literal
from enum import Enum

# OpenAI Responses API schemas

class ChatMessage(BaseModel):
    role: Literal["user", "assistant", "system", "developer"]
    content: str

class ToolCall(BaseModel):
    id: str
    type: Literal["function"] = "function"
    function: dict

class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    tools: Optional[list[dict]] = None
    tool_choice: Optional[str] = None
    stream: bool = False

class ChatResponse(BaseModel):
    id: str
    output: List[Any]
    usage: Optional[dict] = None

class HealthResponse(BaseModel):
    status: str
    timestamp: datetime
    version: str = "1.0.0"

class ErrorResponse(BaseModel):
    error: str
    message: str
    code: int = Field(..., ge=400, le=599)
