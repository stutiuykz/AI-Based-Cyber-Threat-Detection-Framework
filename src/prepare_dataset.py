
from pathlib import Path
import pandas as pd
import numpy as np

project_root = Path(__file__).resolve().parent.parent

data_folder = (
    project_root
    / "dataset"
    / "MachineLearningCSV"
    / "MachineLearningCVE"
)

output_folder = project_root / "dataset"
output_folder.mkdir(exist_ok=True)

files = [
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
]

# Maximum records to retain from each class
SAMPLES_PER_CLASS = 15000

benign_samples = []
attack_samples = []

for filename in files:
    file_path = data_folder / filename

    print(f"\nProcessing: {filename}")

    for chunk in pd.read_csv(
        file_path,
        chunksize=50000,
        low_memory=True
    ):
        chunk.columns = chunk.columns.str.strip()

        chunk["Label"] = chunk["Label"].astype(str).str.strip()

        # Separate benign and attack records
        benign = chunk[chunk["Label"] == "BENIGN"]
        attacks = chunk[chunk["Label"] != "BENIGN"]

        # Collect a random sample from each chunk
        benign_samples.append(benign.sample(
            n=min(len(benign), 1000),
            random_state=42
        ))

        attack_samples.append(attacks.sample(
            n=min(len(attacks), 1000),
            random_state=42
        ))

# Combine collected records
benign_df = pd.concat(benign_samples, ignore_index=True)
attack_df = pd.concat(attack_samples, ignore_index=True)

# Limit each class to the same size
benign_df = benign_df.sample(
    n=min(len(benign_df), SAMPLES_PER_CLASS),
    random_state=42
)

attack_df = attack_df.sample(
    n=min(len(attack_df), SAMPLES_PER_CLASS),
    random_state=42
)

df = pd.concat([benign_df, attack_df], ignore_index=True)

# Shuffle records
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Convert labels to binary values
df["Label"] = (df["Label"] != "BENIGN").astype(int)

# Replace infinite values with missing values
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Remove rows with missing target labels
df = df.dropna(subset=["Label"])

# Save prepared dataset
output_path = output_folder / "prepared_dataset.csv"
df.to_csv(output_path, index=False)

print("\nDataset preparation completed!")
print("Final shape:", df.shape)
print("\nClass distribution:")
print(df["Label"].value_counts())
print("\nSaved to:", output_path)
