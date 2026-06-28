import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)

import joblib


# ==========================
# Load Dataset
# ==========================

DATASET_PATH = "dataset/Phishing_Email.csv"

df = pd.read_csv(DATASET_PATH)

print("Dataset Loaded Successfully!")
print(f"Total Emails: {len(df)}\n")


# ==========================
# Data Cleaning
# ==========================

# Keep only required columns
df = df[["Email Text", "Email Type"]]

# Remove missing values
df.dropna(inplace=True)

# Remove duplicate emails
df.drop_duplicates(inplace=True)

# Convert labels to numbers
label_map = {
    "Safe Email": 0,
    "Phishing Email": 1
}

df["Email Type"] = df["Email Type"].map(label_map)

print(df.head())
print("\nDataset cleaned successfully.\n")


# ==========================
# Split Dataset
# ==========================

X = df["Email Text"]
y = df["Email Type"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# ==========================
# Create AI Pipeline
# ==========================

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        stop_words="english",
        max_features=10000
    )),
    ("classifier", MultinomialNB())
])


# ==========================
# Train Model
# ==========================

print("Training model...\n")

model.fit(X_train, y_train)

print("Training Complete!\n")


# ==========================
# Test Accuracy
# ==========================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("=" * 40)
print(f"Model Accuracy : {accuracy * 100:.2f}%")
print("=" * 40)

print("\nClassification Report:\n")
print(classification_report(y_test, predictions))

print("Confusion Matrix:\n")
print(confusion_matrix(y_test, predictions))


# ==========================
# Save Model
# ==========================

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/phishing_detector.pkl")

print("\nModel saved successfully!")
print("Location : models/phishing_detector.pkl")