import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/developer_activity.csv")

# Display the dataset
print("Developer Activity Dataset:")
print(df.head())

# Display dataset dimensions
print("\nDataset Shape:", df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())