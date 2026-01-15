import joblib
import os

# project_root/ml/intent_predict.py
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "models", "intent_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "models", "vectorizer.pkl")

print("Loading model from:", MODEL_PATH)
print("Loading vectorizer from:", VECTORIZER_PATH)

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)

def predict_intent(command):
    X = vectorizer.transform([command])
    return model.predict(X)[0]
