🛡️ ScamShield AI

An AI-powered message classification system designed to detect suspicious messages, spam, and potential scams using machine learning and rule-based detection.

🚀 Features

- Real-time message analysis
- Safe, Spam, Scam, and Uncertain classifications
- Machine learning and rule-based detection
- Prediction confidence and explanation
- Interactive React dashboard
- Telegram bot integration
- MongoDB prediction history
- REST API using FastAPI
- Docker Compose support
- Automated testing with pytest

🛠️ Technology Stack

Component| Technology
Backend| Python, FastAPI
Frontend| React, Vite
Machine Learning| Scikit-learn, TF-IDF, Logistic Regression
Database| MongoDB Atlas
Bot Integration| Telegram, Twilio
Containerization| Docker, Docker Compose
Testing| Pytest

🏗️ System Architecture

1. A user submits a message through the dashboard or Telegram bot.
2. The FastAPI backend receives the message.
3. The detection engine analyzes it using rules and machine learning.
4. The system returns a classification and explanation.
5. The prediction is stored in MongoDB for history tracking.

📊 Classification Categories

- Safe: Ordinary, non-suspicious messages.
- Spam: Promotional or unwanted messages.
- Scam: Messages matching suspicious patterns.
- Uncertain: Messages with insufficient classification confidence.

⚙️ Installation

Prerequisites

- Docker Desktop
- MongoDB Atlas account
- Telegram bot token

Environment Variables

Create a ".env" file in the project root.

MONGO_URL=your_mongodb_connection_string
TELEGRAM_BOT_TOKEN=your_telegram_bot_token

Never commit your ".env" file or credentials to GitHub.

Run with Docker

docker compose up --build -d

Access the Application

- Frontend: http://localhost:5173
- API documentation: http://localhost:8000/docs
- Prediction history: http://localhost:8000/history

🔌 API Endpoints

Method| Endpoint| Description
GET| "/"| API status
GET| "/health"| Health check
POST| "/predict"| Analyze a message
GET| "/history"| Retrieve prediction history

Example Request

{
  "message": "Buy one get one free! Shop now!"
}

🤖 Telegram Bot

The Telegram bot allows users to submit messages and receive classification results directly in Telegram.

🧪 Automated Testing

Run the tests inside the backend container:

docker compose exec backend python -m pytest tests/ -v

📁 Project Structure

scamshield-ai/
├── main.py
├── model.py
├── database.py
├── telegram_bot.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── frontend/
└── tests/

⚠️ Limitations

The classifier uses a relatively small training dataset. Predictions are not guaranteed to identify every scam or spam message. Further dataset expansion and evaluation are needed.

👤 Author

Varshini Mopidevi

"LinkedIn" (https://www.linkedin.com/in/varshini-mopidevi)