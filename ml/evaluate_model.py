import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)

from ml.train_model import train_model

# ==============================
# MODEL EVALUATION
# ==============================


def evaluate_model():

    # Reuse existing training function

    (model, vectorizer, X_train, X_test, y_train, y_test) = train_model()

    # Predict testing data categories

    y_pred = model.predict(X_test)

    # ==============================
    # EVALUATION METRICS
    # ==============================

    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(y_test, y_pred, average="macro", zero_division=0)

    recall = recall_score(y_test, y_pred, average="macro", zero_division=0)

    f1 = f1_score(y_test, y_pred, average="macro", zero_division=0)

    print("=" * 50)
    print("RESOLVEAI MODEL EVALUATION")
    print("=" * 50)

    print(f"\nAccuracy  : {accuracy:.2%}")
    print(f"Precision : {precision:.2%}")
    print(f"Recall    : {recall:.2%}")
    print(f"F1-score  : {f1:.2%}")

    # ==============================
    # CLASSIFICATION REPORT
    # ==============================

    print("\nClassification Report:")

    print(classification_report(y_test, y_pred, labels=model.classes_, zero_division=0))

    # ==============================
    # CONFUSION MATRIX
    # ==============================

    cm = confusion_matrix(y_test, y_pred, labels=model.classes_)

    cm_df = pd.DataFrame(cm, index=model.classes_, columns=model.classes_)

    print("\nConfusion Matrix:")
    print(cm_df.to_string())

    # ==============================
    # ACTUAL VS PREDICTED
    # ==============================

    results = pd.DataFrame({"Actual": y_test.to_numpy(), "Predicted": y_pred})

    results["Correct"] = results["Actual"] == results["Predicted"]

    print("\nActual vs Predicted:")
    print(results.to_string(index=False))

    # ==============================
    # INCORRECT PREDICTIONS
    # ==============================

    incorrect = results[results["Correct"] == False]

    print("\nIncorrect Predictions:")

    if incorrect.empty:
        print("No incorrect predictions.")

    else:
        print(incorrect.to_string(index=False))

    print("\nTotal testing samples:", len(y_test))

    print("Correct predictions:", results["Correct"].sum())

    print("Incorrect predictions:", len(incorrect))

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "confusion_matrix": cm,
        "results": results,
    }


# ==============================
# EXECUTE EVALUATION
# ==============================

if __name__ == "__main__":
    evaluate_model()
