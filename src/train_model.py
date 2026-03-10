import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

print("Generating synthetic transaction data...")

n = 100000

data = pd.DataFrame({
    "amount": np.random.uniform(10, 10000, n),
    "time": np.random.randint(0, 24, n),
    "location_score": np.random.uniform(0, 1, n),
    "merchant_score": np.random.uniform(0, 1, n)
})

# fraud rule
data["fraud"] = (
    (data["amount"] > 5000) &
    (data["location_score"] > 0.8) &
    (data["merchant_score"] > 0.8)
).astype(int)

print("Fraud cases:", data["fraud"].sum())

X = data.drop("fraud", axis=1)
y = data["fraud"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

print("Training model...")

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print(classification_report(y_test, y_pred))

joblib.dump(model, "models/fraud_model.pkl")

print("✅ Model saved!")