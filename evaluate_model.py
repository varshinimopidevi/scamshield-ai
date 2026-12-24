from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from model import analyze_news

# Fresh test messages
test_data = [
    ("The plumber is coming at noon.", "Safe"),
    ("I left my keys on your desk.", "Safe"),
    ("Can you bring an umbrella?", "Safe"),
    ("Grandma called while you were out.", "Safe"),
    ("Members get twenty percent off all shoes.", "Spam"),
    ("Browse our clearance racks before Sunday.", "Spam"),
    ("Use code WEEKEND for free shipping.", "Spam"),
    ("Our new handbag collection is on sale.", "Spam"),
    ("Your account is locked. Verify your account now.", "Scam"),
    ("Send your bank details to collect your prize.", "Scam"),
    ("Please share your OTP to unlock your account.", "Scam"),
    ("Provide your password to restore access.", "Scam")
]

actual = []
predicted = []

for message, expected in test_data:
    result = analyze_news(message)
    prediction = result["prediction"]

    actual.append(expected)
    predicted.append(prediction)

    print(f"Message: {message}")
    print(f"Expected: {expected}")
    print(f"Predicted: {prediction}")
    print(f"Method: {result['method']}\n")

labels = ["Safe", "Spam", "Scam", "Uncertain"]

print("===== EVALUATION RESULTS =====")
print(f"Accuracy: {accuracy_score(actual, predicted):.2%}")

print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(
    actual, predicted, labels=labels, zero_division=0
))

print("===== CONFUSION MATRIX =====")
print("Class order:", labels)
print(confusion_matrix(actual, predicted, labels=labels))