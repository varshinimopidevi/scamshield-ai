import os
import httpx
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/predict"
)


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Welcome to ScamShield AI!\n\n"
        "Send me a suspicious message to analyze."
    )


async def analyze_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.message.text

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                API_URL,
                json={"message": message}
            )
            response.raise_for_status()
            result = response.json()

        confidence = result.get("confidence")

        confidence_text = (
            f"{confidence}%"
            if confidence is not None
            else "Rule-based detection"
        )

        reply = (
            "ScamShield AI Analysis\n\n"
            f"Prediction: {result['prediction']}\n"
            f"Confidence: {confidence_text}\n"
            f"Reason: {result.get('reason', 'Not available')}"
        )

        await update.message.reply_text(reply)

    except Exception as e:
        print(f"Analysis error: {e}")

        await update.message.reply_text(
            "Unable to analyze the message. "
            "Please try again later."
        )


def main():
    if not TOKEN:
        raise ValueError(
            "Telegram bot token is missing"
        )

    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            analyze_message
        )
    )

    print("Telegram bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()