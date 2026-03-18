# test-portfolio-app

## Project Context

This is a **personal/portfolio project** built with:

- **Backend**: FastAPI + SQLAlchemy 2.0
- **Database**: PostgreSQL (local or managed)
- **Task Queue**: Celery + Redis
- **AI Integration**: **OpenAI Responses API** (not Azure)
- **Validation**: Pydantic v2
- **Server**: Personal server with Twingate access

## Architecture

```
test-portfolio-app/
├── app/
│   ├── main.py          # FastAPI + OpenAI client init
│   ├── models/          # Pydantic schemas
│   ├── tasks/           # Celery workers (can use OpenAI)
│   ├── db/              # Database connection
│   └── routers/         # API routes (includes /chat, /stream-chat)
├── tests/
└── docs/
```

## Key Endpoints

- `GET /health` - Health check
- `POST /api/v1/chat` - OpenAI Responses API chat
- `POST /api/v1/stream-chat` - Streaming chat

## Development

1. `cp .env.example .env` and add your OpenAI key
2. `docker-compose up -d`
3. API at http://localhost:8000

## Deployment

This app binds to localhost:8000 - access via **Twingate** from your personal server.
See `personal-infra-deployer` skill for deployment scripts.

## AI Assistant Instructions

When working on this project:
- Use the OpenAI Responses API (not chat.completions)
- Keep code clean for portfolio showcasing
- Prefer async patterns throughout
- Environment variables for all configuration
- No hardcoded secrets
