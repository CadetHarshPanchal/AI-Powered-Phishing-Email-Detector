import joblib

model = joblib.load("models/phishing_detector.pkl")


def predict_email(email):

    prediction = model.predict([email])[0]

    probability = model.predict_proba([email])[0]

    confidence = round(max(probability) * 100, 2)

    return {
        "prediction": prediction,
        "confidence": confidence,
        "safe": round(probability[0] * 100, 2),
        "phishing": round(probability[1] * 100, 2),
    }