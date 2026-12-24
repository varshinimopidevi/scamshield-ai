from model import analyze_news


def test_safe_message():
    result = analyze_news("I will meet you tomorrow.")
    assert result["prediction"] == "Safe"


def test_spam_message():
    result = analyze_news("Buy one get one free shop now")
    assert result["prediction"] == "Spam"


def test_scam_message():
    result = analyze_news("Please share your OTP to continue.")
    assert result["prediction"] == "Scam"


def test_prediction_structure():
    result = analyze_news("Please call me tomorrow.")

    assert "prediction" in result
    assert "method" in result
    assert "confidence" in result