from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.crud import get_persona_profile
from app.prompt_builder import build_system_prompt
from app.ai_service import get_gemini_reply

app = FastAPI(title="Echo API", version="0.3.0")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class ChatRequest(BaseModel):
    persona_id: int
    message: str


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "echo-backend"}


@app.get("/personas/{persona_id}")
def read_persona(persona_id: int, db: Session = Depends(get_db)):
    profile = get_persona_profile(db, persona_id)
    if profile is None:
        raise HTTPException(status_code=404, detail="Persona not found")
    return profile


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    profile = get_persona_profile(db, payload.persona_id)
    if profile is None:
        raise HTTPException(status_code=404, detail="Persona not found")

    system_prompt = build_system_prompt(profile)
    reply = get_gemini_reply(system_prompt, payload.message)
    return {"reply": reply}