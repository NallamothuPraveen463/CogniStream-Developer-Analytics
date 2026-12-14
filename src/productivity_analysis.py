import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_developer_activity.csv")

# Calculate sample productivity score
df["productivity_score"] = (
    (df["commits"] * 2)
    + (df["tasks_completed"] * 3)
    + (df["focus_hours"] * 2)
    - df["interruptions"]
)

# Display productivity results
print("Developer Productivity Analysis:")
print(df[["developer_id", "productivity_score"]])

# Calculate average productivity score
print("\nAverage Productivity Score:",
      df["productivity_score"].mean())

# Save analysis results
df.to_csv("dataset/productivity_results.csv", index=False)

print("\nProductivity Analysis Completed Successfully!")