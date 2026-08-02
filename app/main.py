from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.database.database import Base, engine
from app.ai.groq_service import get_ai_response


app = FastAPI()


# Database
Base.metadata.create_all(bind=engine)


# Templates
templates = Jinja2Templates(
    directory="app/templates"
)


# Chat Model
class ChatRequest(BaseModel):
    message: str



# =========================
# FIRST PAGE (LOGIN)
# =========================

@app.get("/")
async def root():

    return RedirectResponse(
        url="/login"
    )



# =========================
# LOGIN PAGE
# =========================

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={}
    )



# =========================
# LOGIN BUTTON ACTION
# =========================

@app.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...)
):

    # आत्ता direct login
    # नंतर database check करू

    return RedirectResponse(
        url="/index",
        status_code=303
    )



# =========================
# REGISTER PAGE
# =========================

@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={}
    )



# =========================
# REGISTER ACTION
# =========================

@app.post("/register")
async def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...)
):

    # नंतर database मध्ये save करू

    return RedirectResponse(
        url="/login",
        status_code=303
    )



# =========================
# CHATBOT PAGE
# =========================

@app.get("/index", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )
    # =========================
# HISTORY PAGE
# =========================

@app.get("/history", response_class=HTMLResponse)
async def history(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={}
    )


# =========================
# CHAT API
# =========================

@app.post("/chat")
async def chat(data: ChatRequest):

    user_message = data.message

    try:

        ai_reply = get_ai_response(user_message)

        return {
            "reply": ai_reply
        }


    except Exception as e:

        print("ERROR:", e)

        return {
            "reply": f"❌ Error: {str(e)}"
        }
    # =========================
# ABOUT PAGE
# =========================

@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={}
    )
# =========================
# CONTACT PAGE
# =========================

@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={}
    )