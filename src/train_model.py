
from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "dataset" / "prepared_dataset.csv"
MODEL_DIR = PROJECT_ROOT / "models"

MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "cyber_threat_model.pkl"
METRICS_PATH = MODEL_DIR / "model_metrics.json"

# Load dataset
print("Loading prepared dataset...")
df = pd.read_csv(DATA_PATH)

# Separate features and target
X = df.drop(columns=["Label"])
y = df["Label"].astype(int)

# Keep numeric features only
X = X.select_dtypes(include=[np.number])

# Replace infinite values
X = X.replace([np.inf, -np.inf], np.nan)

# Remove columns containing no usable values
X = X.dropna(axis=1, how="all")

print("Dataset shape:", X.shape)

# Split dataset
print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

# Build model pipeline
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=50,
        max_depth=20,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )),
])

# Train model
print("\nTraining Random Forest model...")
model.fit(X_train, y_train)

print("Training completed!")

# Generate predictions
y_pred = model.predict(X_test)

# Evaluate model
print("\n========== MODEL EVALUATION ==========")

accuracy = accuracy_score(y_test, y_pred)

report = classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Benign", "Attack"],
    output_dict=True,
    zero_division=0,
)

matrix = confusion_matrix(
    y_test,
    y_pred,
    labels=[0, 1],
)

print(f"\nAccuracy: {accuracy:.4f}")

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Benign", "Attack"],
    zero_division=0,
))

print("\nConfusion Matrix:")
print(matrix)

# Prepare metrics for dashboard
metrics = {
    "accuracy": float(accuracy),
    "precision": float(report["Attack"]["precision"]),
    "recall": float(report["Attack"]["recall"]),
    "f1_score": float(report["Attack"]["f1-score"]),
    "test_records": int(len(y_test)),
    "training_records": int(len(y_train)),
    "total_features": int(X.shape[1]),
    "confusion_matrix": matrix.tolist(),
    "classification_report": report,
    "model_name": "Random Forest",
    "test_size": 0.2,
    "random_state": 42,
}

# Save evaluation metrics
with open(METRICS_PATH, "w", encoding="utf-8") as file:
    json.dump(metrics, file, indent=4)

# Save trained model and feature names
joblib.dump({
    "model": model,
    "features": X.columns.tolist(),
}, MODEL_PATH)

print("\nModel saved successfully!")
print("Model location:", MODEL_PATH)

print("\nEvaluation metrics saved successfully!")
print("Metrics location:", METRICS_PATH)
