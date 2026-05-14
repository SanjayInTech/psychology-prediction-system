import numpy as np
import pandas as pd

N_SAMPLES = 1000
N_QUESTIONS = 21

STRESS_INDICES = list(range(0, 7))
ANXIETY_INDICES = list(range(7, 15))
DEPRESSION_INDICES = list(range(15, 21))

rng = np.random.default_rng(42)

def assign_label(row):
    stress = sum(row[STRESS_INDICES])
    anxiety = sum(row[ANXIETY_INDICES])
    depression = sum(row[DEPRESSION_INDICES])

    if depression >= 12:
        return "Depression"
    if anxiety >= 12:
        return "Anxiety"
    if stress >= 12:
        return "Stress"
    if depression >= 8 and anxiety >= 8:
        return "Anxiety"
    if stress >= 8:
        return "Stress"
    return "Normal"


rows = []
labels = []

for _ in range(N_SAMPLES):
    label = rng.choice(["Normal", "Stress", "Anxiety", "Depression"], p=[0.3, 0.3, 0.25, 0.15])

    if label == "Normal":
        row = rng.integers(0, 2, size=N_QUESTIONS)
    elif label == "Stress":
        row = rng.integers(0, 4, size=N_QUESTIONS)
        row[STRESS_INDICES] = np.clip(row[STRESS_INDICES] + rng.integers(0, 2), 0, 3)
    elif label == "Anxiety":
        row = rng.integers(0, 4, size=N_QUESTIONS)
        row[ANXIETY_INDICES] = np.clip(row[ANXIETY_INDICES] + rng.integers(0, 2), 0, 3)
    elif label == "Depression":
        row = rng.integers(0, 4, size=N_QUESTIONS)
        row[DEPRESSION_INDICES] = np.clip(row[DEPRESSION_INDICES] + rng.integers(0, 2), 0, 3)

    row = np.clip(row, 0, 3)
    assigned = assign_label(row)
    rows.append(row)
    labels.append(assigned)

df = pd.DataFrame(rows, columns=[f"q{i+1}" for i in range(N_QUESTIONS)])
df["label"] = labels
df.to_csv("synthetic_data.csv", index=False)
print(f"Generated {N_SAMPLES} samples with distribution:")
print(df["label"].value_counts())
