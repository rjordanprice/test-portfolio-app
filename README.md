# test-portfolio-app

Personal FastAPI application with OpenAI Responses API integration.

## Quick Start

```bash
# Setup
cp .env.example .env
# Add your OPENAI_API_KEY to .env

# Run
docker-compose up -d

# Or locally
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Services

| Service | Port | Description |
|---------|------|-------------|
| FastAPI | 8000 | Main app (localhost only) |
| PostgreSQL | 5432 | Database (localhost only) |
| Redis | 6379 | Task broker (localhost only) |

Access via **Twingate** when deployed to your server.

## API Documentation

Once running, visit: http://localhost:8000/docs

### Example: Chat with OpenAI

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

## Project Structure

See `agent.md` for full context.
