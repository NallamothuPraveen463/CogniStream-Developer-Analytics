import pandas as pd
import matplotlib.pyplot as plt
import os

# Load final analysis dataset
df = pd.read_csv("dataset/cognitive_load_results.csv")

# Create visualization folder
os.makedirs("visualizations", exist_ok=True)

# Graph 1: Productivity Analysis
plt.figure(figsize=(8, 5))
plt.bar(df["developer_id"], df["productivity_score"],
        color="skyblue")
plt.title("Developer Productivity Analysis")
plt.xlabel("Developer ID")
plt.ylabel("Productivity Score")
plt.tight_layout()
plt.savefig("visualizations/productivity.png")
plt.close()

# Graph 2: Flow State Analysis
plt.figure(figsize=(8, 5))
plt.bar(df["developer_id"], df["flow_score"],
        color="lightgreen")
plt.title("Developer Flow State Analysis")
plt.xlabel("Developer ID")
plt.ylabel("Flow Score (%)")
plt.tight_layout()
plt.savefig("visualizations/flow_state.png")
plt.close()

# Graph 3: Cognitive Load Analysis
plt.figure(figsize=(8, 5))
plt.bar(df["developer_id"], df["cognitive_load_score"],
        color="orange")
plt.title("Developer Cognitive Load Analysis")
plt.xlabel("Developer ID")
plt.ylabel("Cognitive Load Score")
plt.tight_layout()
plt.savefig("visualizations/cognitive_load.png")
plt.close()

print("All 3 Visualizations Created Successfully!")