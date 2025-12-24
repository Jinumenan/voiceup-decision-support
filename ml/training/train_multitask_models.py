import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score


DATASET_PATH = os.path.join( "data", "labeled", "complaints_training.csv")
ARTIFACT_DIR = os.path.join( "artifacts")


def train_and_save():
    # 1) Load dataset
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)

    required_cols = {"text", "main_category", "sub_category", "priority_level"}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"CSV must contain columns: {required_cols}")

    # Clean
    df["text"] = df["text"].astype(str).fillna("").str.strip()
    df = df[df["text"].str.len() > 0].copy()

    # 2) Prepare X and y
    X = df["text"].values
    y_main = df["main_category"].astype(str).values
    y_sub = df["sub_category"].astype(str).values
    y_pri = df["priority_level"].astype(str).values  # keep as string for encoding

    # 3) Train/Test split (same split for all tasks)
    X_train, X_test, y_main_train, y_main_test, y_sub_train, y_sub_test, y_pri_train, y_pri_test = train_test_split(
        X, y_main, y_sub, y_pri,
        test_size=0.2,
        random_state=42,
        shuffle=True
    )

    # 4) TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        max_features=20000
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # 5) Label encoders
    main_encoder = LabelEncoder()
    sub_encoder = LabelEncoder()
    pri_encoder = LabelEncoder()

    y_main_train_enc = main_encoder.fit_transform(y_main_train)
    y_main_test_enc = main_encoder.transform(y_main_test)

    y_sub_train_enc = sub_encoder.fit_transform(y_sub_train)
    y_sub_test_enc = sub_encoder.transform(y_sub_test)

    y_pri_train_enc = pri_encoder.fit_transform(y_pri_train)
    y_pri_test_enc = pri_encoder.transform(y_pri_test)

    # 6) Models (Logistic Regression)
    main_model = LogisticRegression(max_iter=2000)
    sub_model = LogisticRegression(max_iter=4000)
    pri_model = LogisticRegression(max_iter=2000)

    main_model.fit(X_train_vec, y_main_train_enc)
    sub_model.fit(X_train_vec, y_sub_train_enc)
    pri_model.fit(X_train_vec, y_pri_train_enc)

    # 7) Evaluate quickly (prints to terminal)
    def eval_model(name, model, y_true, y_true_enc, encoder):
        y_pred_enc = model.predict(X_test_vec)
        acc = accuracy_score(y_true_enc, y_pred_enc)
        print("\n==============================")
        print(f"{name} Accuracy: {acc:.4f}")
        print("==============================")
        # print readable report
        y_pred = encoder.inverse_transform(y_pred_enc)
        print(classification_report(y_true, y_pred, zero_division=0))

    eval_model("Main Category", main_model, y_main_test, y_main_test_enc, main_encoder)
    eval_model("Sub Category", sub_model, y_sub_test, y_sub_test_enc, sub_encoder)
    eval_model("Priority Level", pri_model, y_pri_test, y_pri_test_enc, pri_encoder)

    # 8) Save artifacts
    os.makedirs(ARTIFACT_DIR, exist_ok=True)

    joblib.dump(vectorizer, os.path.join(ARTIFACT_DIR, "tfidf_vectorizer.joblib"))

    joblib.dump(main_model, os.path.join(ARTIFACT_DIR, "main_category_model.joblib"))
    joblib.dump(sub_model, os.path.join(ARTIFACT_DIR, "sub_category_model.joblib"))
    joblib.dump(pri_model, os.path.join(ARTIFACT_DIR, "priority_level_model.joblib"))

    joblib.dump(main_encoder, os.path.join(ARTIFACT_DIR, "main_category_encoder.joblib"))
    joblib.dump(sub_encoder, os.path.join(ARTIFACT_DIR, "sub_category_encoder.joblib"))
    joblib.dump(pri_encoder, os.path.join(ARTIFACT_DIR, "priority_level_encoder.joblib"))

    print("\n Training complete. Artifacts saved in:", ARTIFACT_DIR)


if __name__ == "__main__":
    train_and_save()
