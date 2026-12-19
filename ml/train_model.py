from sklearn.naive_bayes import MultinomialNB

from ml.preprocess import prepare_features

# ==============================
# TRAIN MACHINE LEARNING MODEL
# ==============================


def train_model():

    # Reuse existing preprocessing function

    (X_train, X_test, y_train, y_test, vectorizer) = prepare_features()

    # Initialize Naive Bayes model

    model = MultinomialNB(alpha=1.0)

    # Train the model

    model.fit(X_train, y_train)

    return (model, vectorizer, X_train, X_test, y_train, y_test)


# ==============================
# TEST MODEL TRAINING
# ==============================

if __name__ == "__main__":
    (model, vectorizer, X_train, X_test, y_train, y_test) = train_model()

    print("Model trained successfully!")

    print("\nAlgorithm:")
    print(type(model).__name__)

    print("\nNumber of training samples:")
    print(X_train.shape[0])

    print("\nNumber of features:")
    print(model.n_features_in_)

    print("\nNumber of categories:")
    print(len(model.classes_))

    print("\nLearned categories:")

    for category in model.classes_:
        print(category)

    print("\nTraining samples per category:")
    print(model.class_count_)

    print("\nClass prior probabilities:")

    import numpy as np

    for category, probability in zip(model.classes_, np.exp(model.class_log_prior_)):
        print(category, round(probability, 4))
