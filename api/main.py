from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import uvicorn
import os

app = FastAPI(title="AI Support SaaS - API (dev)")

# Simple in-memory example for dev usage
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/ai_support")

class RegisterIn(BaseModel):
    email: str
    password: str
    org_name: str

@app.post("/auth/register")
async def register(payload: RegisterIn):
    # NOTE: Replace with real DB + password hashing in production
    return {"status": "ok", "message": "register endpoint (dev). Store user in DB in real implementation."}

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/chat")
async def chat(message: dict):
    msg = message.get("message")
    if not msg:
        raise HTTPException(status_code=400, detail="message required")
    # Dev placeholder: echo with stub citation
    answer = f"DEV-ECHO: I received: {msg}"
    return {"conversation_id": "dev-conv-1", "answer": answer, "citations": [{"title":"Dev doc","uri":"https://example.com/dev"}], "confidence": 0.6}

if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
