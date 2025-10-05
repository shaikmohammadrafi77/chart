import joblib, os

model_path = os.path.join('models', 'severity_model.pkl')
vectorizer_path = os.path.join('models', 'vectorizer.pkl')

severity_model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

def predict_severity(title, description, steps):
    text = f"{title} {description} {steps}"
    X = vectorizer.transform([text])
    return severity_model.predict(X)[0]
