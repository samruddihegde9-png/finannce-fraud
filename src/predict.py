import joblib
import numpy as np

model = joblib.load("models/fraud_model.pkl")

def predict_transaction(amount, time, location_score, merchant_score):

    features = np.array([
        [amount, time, location_score, merchant_score]
    ])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    return prediction, probability