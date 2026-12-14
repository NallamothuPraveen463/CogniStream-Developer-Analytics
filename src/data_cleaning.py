import pandas as pd

# Load dataset
df = pd.read_csv("dataset/developer_activity.csv")

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Save cleaned dataset
df.to_csv("dataset/cleaned_developer_activity.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned Dataset Shape:", df.shape)