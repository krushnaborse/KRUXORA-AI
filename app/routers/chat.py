from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.models.chat import ChatRequest
from app.ai.groq_service import get_ai_response
from app.database.database import get_db
from app.services.history_service import save_chat

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@router.post("/chat")
async def chat(data: ChatRequest, db: Session = Depends(get_db)):
    try:
        reply = get_ai_response(data.message)

        # Save chat in database
        save_chat(db, data.message, reply)

        return {
            "response": reply
        }

    except Exception as e:
        print(e)
        return {
            "response": "❌ Error while connecting to AI."
        }