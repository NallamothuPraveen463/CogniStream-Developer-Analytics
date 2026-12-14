import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_developer_activity.csv")

# Dataset summary
print("Dataset Summary:")
print(df.describe())

# Total developers
print("\nTotal Developers:", df["developer_id"].nunique())

# Average coding hours
print("Average Coding Hours:", df["coding_hours"].mean())

# Total commits
print("Total Commits:", df["commits"].sum())

# Average focus hours
print("Average Focus Hours:", df["focus_hours"].mean())

# Average interruptions
print("Average Interruptions:", df["interruptions"].mean())

# Total completed tasks
print("Total Tasks Completed:", df["tasks_completed"].sum())

print("\nEDA Completed Successfully!")