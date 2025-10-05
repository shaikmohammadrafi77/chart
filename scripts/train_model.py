import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib, os

# Load historical bug data
data = pd.read_csv('models/training_data/historical_bugs.csv')

# Combine text fields
data['text'] = data['title'] + ' ' + data['description'] + ' ' + data['steps_to_reproduce']
X = data['text']
y = data['severity']

# TF-IDF vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X_vec = vectorizer.fit_transform(X)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X_vec, y, test_size=0.2, random_state=42)

# Random Forest model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Save model and vectorizer
joblib.dump(model, 'models/severity_model.pkl')
joblib.dump(vectorizer, 'models/vectorizer.pkl')
print("Model and vectorizer saved.")
