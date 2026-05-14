import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score
from sklearn.svm import SVC
from sklearn.ensemble import GradientBoostingClassifier
import joblib

df = pd.read_csv("synthetic_data.csv")
X = df.drop("label", axis=1).values
y = df["label"].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

models = {
    "Random Forest": RandomForestClassifier(
        n_estimators=200, max_depth=10, random_state=42
    ),
    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=200, max_depth=5, random_state=42
    ),
    "SVM": SVC(kernel="rbf", probability=True, random_state=42),
}

best_model = None
best_score = 0

for name, model in models.items():
    scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"\n{'='*40}")
    print(f"{name}")
    print(f"{'='*40}")
    print(f"Cross-val accuracy: {scores.mean():.4f} (+/- {scores.std()*2:.4f})")
    print(f"Test accuracy: {acc:.4f}")
    print(f"\nClassification Report:\n{classification_report(y_test, y_pred)}")

    if acc > best_score:
        best_score = acc
        best_model = model
        best_name = name

print(f"\n{'='*40}")
print(f"Best model: {best_name} with accuracy: {best_score:.4f}")
print(f"{'='*40}")

final_model = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
final_model.fit(X_train, y_train)
y_pred_final = final_model.predict(X_test)
final_acc = accuracy_score(y_test, y_pred_final)
print(f"Final model accuracy: {final_acc:.4f}")

joblib.dump(final_model, "model.pkl")
print("Model saved as model.pkl")
