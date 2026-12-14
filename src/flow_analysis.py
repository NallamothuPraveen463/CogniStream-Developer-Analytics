import pandas as pd

# Load productivity results
df = pd.read_csv("dataset/productivity_results.csv")

# Calculate focus percentage
df["flow_score"] = (
    df["focus_hours"] /
    df["coding_hours"].replace(0, float("nan"))
) * 100

df["flow_score"] = df["flow_score"].round(2)

# Classify flow levels
def classify_flow(score):
    if pd.isna(score):
        return "Unknown"
    elif score >= 70:
        return "High"
    elif score >= 40:
        return "Moderate"
    else:
        return "Low"

df["flow_level"] = df["flow_score"].apply(classify_flow)

# Display results
print("Developer Flow State Analysis:")
print(df[["developer_id", "flow_score", "flow_level"]])

# Save results
df.to_csv("dataset/flow_results.csv", index=False)

print("\nFlow State Analysis Completed Successfully!")