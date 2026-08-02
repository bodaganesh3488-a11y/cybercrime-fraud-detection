import pandas as pd
import joblib

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

import pandas as pd

data = pd.read_csv("spam.csv", encoding="latin-1")

# Keep only the first two columns
data = data.iloc[:, :2]

# Rename them
data.columns = ["label", "message"]

# Convert labels
data["label"] = data["label"].map({"ham": 0, "spam": 1})

# Create vectorizer
vectorizer = CountVectorizer()

X = vectorizer.fit_transform(data["message"])
y = data["label"]

# Train model
model = MultinomialNB()
model.fit(X, y)

# Save model
joblib.dump(model, "spam_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("✅ Message model trained successfully!")