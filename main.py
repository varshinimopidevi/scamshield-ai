from fastapi import FastAPI, Form, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from twilio.twiml.messaging_response import MessagingResponse
from model import analyze_news
from database import db

app = FastAPI(title="WhatsApp Scam Guard API")

# Allow the React frontend to access the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://scamshield-ai-pearl.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class MessageRequest(BaseModel):
    message: str = Field(min_length=1, max_length=5000)


@app.get("/")
def home():
    return {"status": "AI Bot is Online"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict")
async def predict(data: MessageRequest):
    result = analyze_news(data.message)

    await db.log_result(
        phone="web",
        message=data.message,
        verdict=result["prediction"],
        score=result["confidence"]
    )

    return {
        "message": data.message,
        **result
    }


@app.get("/history")
async def history():
    return await db.get_history()


@app.post("/whatsapp")
async def handle_whatsapp(
    From: str = Form(...),
    Body: str = Form(...)
):
    result = analyze_news(Body)

    await db.log_result(
        phone=From,
        message=Body,
        verdict=result["prediction"],
        score=result["confidence"]
    )

    verdict = result["prediction"]

    reply = (
        f"*VERDICT: {verdict.upper()}*\n\n"
        f"Reason: {result['reason']}"
    )

    if result["confidence"] is not None:
        reply += f"\nModel confidence: {result['confidence']}%"

    if verdict == "Scam":
        reply += "\n\nWarning: Do not share passwords or OTPs."
    elif verdict == "Spam":
        reply += "\n\nThis may be an unwanted message."
    else:
        reply += "\n\nThis result does not guarantee safety."

    twilio_resp = MessagingResponse()
    twilio_resp.message(reply)

    return Response(
        content=str(twilio_resp),
        media_type="application/xml"
    )