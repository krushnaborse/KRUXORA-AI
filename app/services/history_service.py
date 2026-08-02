from sqlalchemy.orm import Session
from app.database.models import ChatHistory


def save_chat(db: Session, user_message: str, ai_message: str):
    chat = ChatHistory(
        user_message=user_message,
        ai_message=ai_message
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)

    return chat