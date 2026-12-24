from model import analyze_news

messages = [
    "Hi, I will meet you tomorrow.",
    "Buy one get one free! Shop now!",
    "Get 50% off on all products today.",
    "Your bank account has been suspended.",
    "Please share your OTP immediately.",
    "Congratulations! You have won a cash prize."
]

print("\n===== SCAMSHIELD AI TEST =====\n")

for message in messages:
    result = analyze_news(message)

    print("Message:", message)
    print("Prediction:", result["prediction"])
    print("Confidence:", result["confidence"])
    print("Reason:", result["reason"])
    print("Method:", result["method"])
    print("-" * 50)