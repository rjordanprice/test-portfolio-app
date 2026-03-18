from app.tasks.celery_config import celery_app
from app.db.connection import get_db_session
import openai
import os

@celery_app.task(bind=True, max_retries=3)
def process_background_task(self, data: dict):
    '''Example background task with OpenAI integration'''
    try:
        client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Example: Process data with OpenAI
        if data.get('use_ai'):
            response = client.responses.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                input=[{"role": "user", "content": data.get('prompt', '')}]
            )
            return {
                "status": "completed",
                "ai_output": response.output,
                "data": data
            }
        
        return {"status": "completed", "data": data}
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)

@celery_app.task(bind=True)
def analyze_with_openai(self, content: str, task_type: str):
    '''Background OpenAI analysis task'''
    client = openai.OpenAI()
    
    prompts = {
        "summarize": f"Summarize this content: {content}",
        "extract": f"Extract key information: {content}",
        "classify": f"Classify this: {content}"
    }
    
    response = client.responses.create(
        model="gpt-4o-mini",
        input=[{"role": "user", "content": prompts.get(task_type, content)}]
    )
    
    return {
        "task_type": task_type,
        "result": response.output,
        "model": response.model
    }
