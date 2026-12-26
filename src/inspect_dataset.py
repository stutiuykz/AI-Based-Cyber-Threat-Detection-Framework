
from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

data_folder = (
    project_root
    / "dataset"
    / "MachineLearningCSV"
    / "MachineLearningCVE"
)

files = [
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
]

for filename in files:
    file_path = data_folder / filename

    print("\n" + "=" * 60)
    print("FILE:", filename)
    print("=" * 60)

    label_counts = {}

    # Read 50,000 rows at a time to conserve RAM
    for chunk in pd.read_csv(
        file_path,
        chunksize=50000,
        low_memory=True
    ):
        # Remove extra spaces from column names
        chunk.columns = chunk.columns.str.strip()

        labels = chunk["Label"].astype(str).str.strip()
        counts = labels.value_counts()

        for label, count in counts.items():
            label_counts[label] = (
                label_counts.get(label, 0) + int(count)
            )

    print("\nFull dataset label distribution:")
    for label, count in sorted(label_counts.items()):
        print(f"{label}: {count:,}")

    print("\nTotal records:", sum(label_counts.values()))

print("\nLabel inspection completed!")
