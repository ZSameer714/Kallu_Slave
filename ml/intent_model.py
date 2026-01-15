import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

X = [
    "open google", "open youtube", "open instagram",
    "search python tutorials", "search this on youtube",
    "find ai roadmap", "look up machine learning",
    "exit", "quit", "stop listening"
]

y = [
    "OPEN", "OPEN", "OPEN",
    "SEARCH", "SEARCH",
    "SEARCH", "SEARCH",
    "EXIT", "EXIT", "EXIT"
]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()
model.fit(X_vec, y)

joblib.dump(model, "models/intent_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")
