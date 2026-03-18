# OpenAI Responses API Examples

This project uses the new OpenAI **Responses API** (not chat.completions).

## Basic Chat

```python
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = await client.responses.create(
    model="gpt-4o-mini",
    input=[{"role": "user", "content": "Hello!"}]
)

print(response.output)
```

## Streaming

```python
stream = await client.responses.create(
    model="gpt-4o-mini",
    input=[{"role": "user", "content": "Hello!"}],
    stream=True
)

async for event in stream:
    print(event)
```

## Tool Calling

```python
response = await client.responses.create(
    model="gpt-4o-mini",
    input=[{"role": "user", "content": "What's the weather?"}],
    tools=[{
        "type": "function",
        "name": "get_weather",
        "parameters": {...}
    }],
    tool_choice="auto"
)

# Check for tool calls
if response.output[0].type == "function_call":
    tool_call = response.output[0]
    # Execute tool...
```

## Background Tasks with Celery

See `app/tasks/workers.py` for OpenAI-in-Celery examples.
