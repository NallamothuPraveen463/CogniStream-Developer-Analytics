
import pandas as pd
import random
from pathlib import Path

# Reproducible sample data
random.seed(42)

# Developer IDs
developers = ["D001", "D002", "D003", "D004", "D005"]

# Generate 30 days
dates = pd.date_range(
    start="2026-11-01",
    periods=30,
    freq="D"
)

records = []

# Generate synthetic developer activity
for date in dates:
    for developer in developers:

        coding_hours = random.randint(3, 8)
        commits = random.randint(1, 12)
        meetings_hours = random.randint(
            0, min(3, 9 - coding_hours)
        )
        interruptions = random.randint(0, 8)
        focus_hours = random.randint(1, coding_hours)
        tasks_completed = random.randint(1, 8)

        records.append({
            "developer_id": developer,
            "date": date.strftime("%Y-%m-%d"),
            "coding_hours": coding_hours,
            "commits": commits,
            "meetings_hours": meetings_hours,
            "interruptions": interruptions,
            "focus_hours": focus_hours,
            "tasks_completed": tasks_completed
        })

# Convert records into DataFrame
df = pd.DataFrame(records)

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "dataset"

DATA_DIR.mkdir(exist_ok=True)

# Save expanded dataset
df.to_csv(
    DATA_DIR / "expanded_developer_activity.csv",
    index=False
)

# Display results
print("Dataset Generated Successfully!")
print("Total Records:", len(df))
print("Total Developers:", df["developer_id"].nunique())
print("Total Days:", df["date"].nunique())
print("Dataset Shape:", df.shape)

print("\nSample Records:")
print(df.head())
