import re
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

# ==============================
# DATASET PATH
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "data" / "incidents_dataset.csv"


# ==============================
# TEXT PREPROCESSING
# ==============================


def clean_text(text):

    # Convert text to lowercase
    text = str(text).lower()

    # Remove unnecessary whitespace
    text = re.sub(r"\s+", " ", text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text


# ==============================
# PREPARE FEATURES
# ==============================


def prepare_features():

    df = pd.read_csv(DATASET_PATH)

    # Apply preprocessing
    df["text"] = df["text"].apply(clean_text)

    # Input features
    X = df["text"]

    # Target labels
    y = df["category"]

    # Split into training and testing datasets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Initialize TF-IDF vectorizer
    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2), min_df=1)

    # Learn vocabulary from training data
    X_train_tfidf = vectorizer.fit_transform(X_train)

    # Transform test data using existing vocabulary
    X_test_tfidf = vectorizer.transform(X_test)

    return (X_train_tfidf, X_test_tfidf, y_train, y_test, vectorizer)


# ==============================
# TEST PREPROCESSING
# ==============================

if __name__ == "__main__":
    (X_train, X_test, y_train, y_test, vectorizer) = prepare_features()

    print("Preprocessing completed successfully!")

    print("\nTraining matrix shape:")
    print(X_train.shape)

    print("\nTesting matrix shape:")
    print(X_test.shape)

    print("\nTraining category distribution:")
    print(y_train.value_counts())

    print("\nTesting category distribution:")
    print(y_test.value_counts())

    print("\nVocabulary size:")
    print(len(vectorizer.get_feature_names_out()))

    print("\nFirst 20 vocabulary features:")
    print(vectorizer.get_feature_names_out()[:20])

    # Test an unseen incident
    sample = clean_text("MySQL connection failed with error 1045")

    sample_vector = vectorizer.transform([sample])

    print("\nSample incident:")
    print(sample)

    print("\nSample vector shape:")
    print(sample_vector.shape)

    print("\nNon-zero TF-IDF features:")

    feature_names = vectorizer.get_feature_names_out()

    for index, value in zip(sample_vector.indices, sample_vector.data):
        print(feature_names[index], round(value, 4))
