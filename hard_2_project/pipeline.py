from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
from pathlib import Path
import numpy as np

ARTIFACTS = Path("artifacts")
ARTIFACTS.mkdir(exist_ok=True)

def train_model():
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    pipe = Pipeline([
        ("scale", StandardScaler()),
        ("model", LogisticRegression(max_iter=500))
    ])
    pipe.fit(X_train, y_train)
    acc = accuracy_score(y_test, pipe.predict(X_test))
    joblib.dump(pipe, ARTIFACTS / "iris_model.joblib")
    print(f"Model trained with accuracy: {acc:.3f}")

def predict(sample):
    model = joblib.load(ARTIFACTS / "iris_model.joblib")
    pred = model.predict([sample])[0]
    print(f"Predicted class: {pred}")
