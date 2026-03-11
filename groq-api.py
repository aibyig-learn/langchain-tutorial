from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq_agent import get_groq_response

app = FastAPI(title="Groq Agent API", description="API to interact with Groq agent", version="1.0.0")

class QuestionRequest(BaseModel):
    question: str

    class Config:
        json_schema_extra = {
            "example": {
                "question": "What is the capital of France?"
            }
        }

@app.post("/ask", summary="Ask the Groq Agent", description="Send a question to the Groq agent and get a response.")
async def ask_question(request: QuestionRequest):
    """
    Endpoint to ask a question to the Groq agent.

    - **question**: The question to ask the agent.
    """
    try:
        response = get_groq_response(request.question)
        return {"response": response}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)