from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import openai
import os

from app.db.connection import init_db
from app.routers import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    # Initialize OpenAI client (Responses API ready)
    app.state.openai = openai.AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    yield
    # Shutdown

app = FastAPI(
    title="test-portfolio-app",
    description="Personal project built with FastAPI",
    version="1.0.0",
    lifespan=lifespan
)

# CORS (configure for your domains)
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

# OpenAI Responses API example endpoint
@app.post("/api/v1/chat")
async def chat_completion(request: dict):
    """
    Example using OpenAI Responses API
    Supports streaming, structured outputs, function calling
    """
    client = app.state.openai
    
    response = await client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        input=request.get("messages", []),
        tools=request.get("tools"),
        tool_choice=request.get("tool_choice"),
        stream=request.get("stream", False)
    )
    
    return {
        "id": response.id,
        "output": response.output,
        "usage": response.usage
    }
