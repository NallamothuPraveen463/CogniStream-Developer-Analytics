import pandas as pd

# Load flow analysis results
df = pd.read_csv("dataset/flow_results.csv")

# Calculate sample cognitive load score
df["cognitive_load_score"] = (
    (df["interruptions"] * 3)
    + (df["meetings_hours"] * 4)
    + (df["coding_hours"] * 2)
)

# Classify cognitive load
def classify_load(score):
    if score >= 35:
        return "High"
    elif score >= 25:
        return "Moderate"
    else:
        return "Low"

df["cognitive_load_level"] = (
    df["cognitive_load_score"].apply(classify_load)
)

# Display results
print("Cognitive Load Analysis:")
print(df[["developer_id",
          "cognitive_load_score",
          "cognitive_load_level"]])

# Save final analysis results
df.to_csv("dataset/cognitive_load_results.csv", index=False)

print("\nCognitive Load Analysis Completed Successfully!")