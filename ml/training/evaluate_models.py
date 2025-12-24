import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix


DATASET_PATH = os.path.join("data", "labeled", "complaints_training.csv")
ARTIFACT_DIR = os.path.join("artifacts")
REPORT_DIR = os.path.join("reports")


def load_artifacts():
    vectorizer = joblib.load(os.path.join(ARTIFACT_DIR, "tfidf_vectorizer.joblib"))

    main_model = joblib.load(os.path.join(ARTIFACT_DIR, "main_category_model.joblib"))
    sub_model = joblib.load(os.path.join(ARTIFACT_DIR, "sub_category_model.joblib"))
    pri_model = joblib.load(os.path.join(ARTIFACT_DIR, "priority_level_model.joblib"))

    main_enc = joblib.load(os.path.join(ARTIFACT_DIR, "main_category_encoder.joblib"))
    sub_enc = joblib.load(os.path.join(ARTIFACT_DIR, "sub_category_encoder.joblib"))
    pri_enc = joblib.load(os.path.join(ARTIFACT_DIR, "priority_level_encoder.joblib"))

    return vectorizer, main_model, sub_model, pri_model, main_enc, sub_enc, pri_enc


def evaluate_one(name, y_true, y_pred, labels_order):
    acc = accuracy_score(y_true, y_pred)
    report = classification_report(y_true, y_pred, zero_division=0)
    cm = confusion_matrix(y_true, y_pred, labels=labels_order)
    return acc, report, cm


def main():
    # 1) Load dataset
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)
    df["text"] = df["text"].astype(str).fillna("").str.strip()
    df = df[df["text"].str.len() > 0].copy()

    X = df["text"].values
    y_main = df["main_category"].astype(str).values
    y_sub = df["sub_category"].astype(str).values
    y_pri = df["priority_level"].astype(str).values

    # 2) Same split used for evaluation
    X_train, X_test, y_main_train, y_main_test, y_sub_train, y_sub_test, y_pri_train, y_pri_test = train_test_split(
        X, y_main, y_sub, y_pri,
        test_size=0.2,
        random_state=42,
        shuffle=True
    )

    # 3) Load artifacts
    if not os.path.exists(ARTIFACT_DIR):
        raise FileNotFoundError(f"Artifacts folder not found: {ARTIFACT_DIR}")

    vectorizer, main_model, sub_model, pri_model, main_enc, sub_enc, pri_enc = load_artifacts()

    # 4) Vectorize test set
    X_test_vec = vectorizer.transform(X_test)

    # 5) Predict encoded labels
    main_pred_enc = main_model.predict(X_test_vec)
    sub_pred_enc = sub_model.predict(X_test_vec)
    pri_pred_enc = pri_model.predict(X_test_vec)

    # 6) Decode predictions to readable labels
    main_pred = main_enc.inverse_transform(main_pred_enc)
    sub_pred = sub_enc.inverse_transform(sub_pred_enc)
    pri_pred = pri_enc.inverse_transform(pri_pred_enc)

    # 7) Evaluate
    main_labels = list(main_enc.classes_)
    sub_labels = list(sub_enc.classes_)
    pri_labels = list(pri_enc.classes_)

    main_acc, main_report, main_cm = evaluate_one("Main Category", y_main_test, main_pred, main_labels)
    sub_acc, sub_report, sub_cm = evaluate_one("Sub Category", y_sub_test, sub_pred, sub_labels)
    pri_acc, pri_report, pri_cm = evaluate_one("Priority Level", y_pri_test, pri_pred, pri_labels)

    # 8) Print results
    print("\n==============================")
    print(f"Main Category Accuracy: {main_acc:.4f}")
    print("==============================")
    print(main_report)

    print("\n==============================")
    print(f"Sub Category Accuracy: {sub_acc:.4f}")
    print("==============================")
    print(sub_report)

    print("\n==============================")
    print(f"Priority Level Accuracy: {pri_acc:.4f}")
    print("==============================")
    print(pri_report)

    # 9) Save reports
    os.makedirs(REPORT_DIR, exist_ok=True)

    # Save confusion matrices as CSV (easy to put in report)
    pd.DataFrame(main_cm, index=main_labels, columns=main_labels).to_csv(os.path.join(REPORT_DIR, "cm_main_category.csv"))
    pd.DataFrame(sub_cm, index=sub_labels, columns=sub_labels).to_csv(os.path.join(REPORT_DIR, "cm_sub_category.csv"))
    pd.DataFrame(pri_cm, index=pri_labels, columns=pri_labels).to_csv(os.path.join(REPORT_DIR, "cm_priority_level.csv"))

    # Save sample predictions (10 rows)
    sample_n = min(10, len(X_test))
    sample_df = pd.DataFrame({
        "text": X_test[:sample_n],
        "actual_main": y_main_test[:sample_n],
        "pred_main": main_pred[:sample_n],
        "actual_sub": y_sub_test[:sample_n],
        "pred_sub": sub_pred[:sample_n],
        "actual_priority": y_pri_test[:sample_n],
        "pred_priority": pri_pred[:sample_n],
    })
    sample_df.to_csv(os.path.join(REPORT_DIR, "sample_predictions.csv"), index=False)

    print("\n Reports saved in:", REPORT_DIR)
    print(" - cm_main_category.csv")
    print(" - cm_sub_category.csv")
    print(" - cm_priority_level.csv")
    print(" - sample_predictions.csv")


if __name__ == "__main__":
    main()
