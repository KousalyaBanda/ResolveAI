from pathlib import Path

import joblib

from ml.train_model import train_model

# ==============================
# MODEL DIRECTORY
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "trained_models"

MODEL_PATH = MODEL_DIR / "incident_model.joblib"

VECTORIZER_PATH = MODEL_DIR / "tfidf_vectorizer.joblib"


# ==============================
# SAVE TRAINED MODEL
# ==============================


def save_model():

    # Reuse existing training function

    (model, vectorizer, X_train, X_test, y_train, y_test) = train_model()

    # Ensure model directory exists

    MODEL_DIR.mkdir(exist_ok=True)

    # Save trained model

    joblib.dump(model, MODEL_PATH)

    # Save fitted vectorizer

    joblib.dump(vectorizer, VECTORIZER_PATH)

    print("Model saved successfully!")

    print("\nModel location:")
    print(MODEL_PATH)

    print("\nVectorizer location:")
    print(VECTORIZER_PATH)

    print("\nModel size:")
    print(MODEL_PATH.stat().st_size, "bytes")

    print("\nVectorizer size:")
    print(VECTORIZER_PATH.stat().st_size, "bytes")


if __name__ == "__main__":
    save_model()
