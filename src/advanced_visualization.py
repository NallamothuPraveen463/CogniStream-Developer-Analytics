import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/cognitive_load_results.csv")

os.makedirs("visualizations", exist_ok=True)

# Select numerical columns
numeric_data = df.select_dtypes(include="number")

# Graph 1: Correlation Heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(numeric_data.corr(),
            annot=True,
            cmap="coolwarm",
            fmt=".2f")
plt.title("Developer Activity Correlation")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()

# Graph 2: Coding Hours vs Productivity
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="coding_hours",
    y="productivity_score",
    hue="developer_id",
    s=150
)
plt.title("Coding Hours vs Productivity")
plt.tight_layout()
plt.savefig("visualizations/coding_vs_productivity.png")
plt.close()

# Graph 3: Interruptions vs Focus Hours
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="interruptions",
    y="focus_hours",
    hue="developer_id",
    s=150
)
plt.title("Interruptions vs Focus Hours")
plt.tight_layout()
plt.savefig("visualizations/interruptions_vs_focus.png")
plt.close()

print("Correlation Analysis Completed Successfully!")
print("All 3 Advanced Visualizations Created!")