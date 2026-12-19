from functools import lru_cache
from pathlib import Path

import joblib

from ml.preprocess import clean_text

# ==============================
# MODEL PATHS
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "trained_models"

MODEL_PATH = MODEL_DIR / "incident_model.joblib"

VECTORIZER_PATH = MODEL_DIR / "tfidf_vectorizer.joblib"


# ==============================
# LOAD SAVED MODEL
# ==============================


@lru_cache(maxsize=1)
def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Run python -m ml.save_model first."
        )

    if not VECTORIZER_PATH.exists():
        raise FileNotFoundError("TF-IDF vectorizer not found.")

    model = joblib.load(MODEL_PATH)

    vectorizer = joblib.load(VECTORIZER_PATH)

    return model, vectorizer


# ==============================
# PREDICT INCIDENT CATEGORY
# ==============================


def predict_incident(title: str, description: str, error_log: str = ""):

    # Load saved model and vectorizer

    model, vectorizer = load_model()

    # Combine incident details

    text = " ".join([title, description, error_log or ""])

    # Reuse existing preprocessing

    text = clean_text(text)

    # Validate input

    if not text:
        raise ValueError("Incident text cannot be empty.")

    # Convert text into TF-IDF features

    features = vectorizer.transform([text])

    # Handle completely unfamiliar vocabulary

    if features.nnz == 0:
        return {
            "category": "Unknown",
            "confidence": 0.0,
            "source": "machine_learning",
            "probabilities": {},
        }

    # Predict category

    prediction = model.predict(features)[0]

    # Get category probabilities

    probabilities = model.predict_proba(features)[0]

    # Get highest probability

    confidence = float(max(probabilities))

    # Combine categories and probabilities

    category_probabilities = {
        category: round(float(probability), 4)
        for category, probability in zip(model.classes_, probabilities)
    }

    # Return prediction result

    return {
        "category": str(prediction),
        "confidence": round(confidence, 4),
        "source": "machine_learning",
        "probabilities": category_probabilities,
    }


# ==============================
# TEST PREDICTION
# ==============================

if __name__ == "__main__":
    title = input("Enter incident title: ")

    description = input("Enter description: ")

    error_log = input("Enter error log: ")

    result = predict_incident(title, description, error_log)

    print("\n" + "=" * 45)

    print("RESOLVEAI ML PREDICTION")

    print("=" * 45)

    print("\nPredicted category:", result["category"])

    print(f"Confidence: {result['confidence']:.2%}")

    print("Source:", result["source"])

    print("\nCategory probabilities:")

    sorted_probabilities = sorted(
        result["probabilities"].items(), key=lambda item: item[1], reverse=True
    )

    for category, probability in sorted_probabilities:
        print(f"{category}: {probability:.2%}")
