# DMV302T1a.py

import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset with NO HEADER
df = pd.read_csv("DMVA3T1.csv", header=None)
df.columns = ["X", "Y", "Z"]  # assign proper names

# Your student ID last digit
last_digit = 3

# Choose projection based on rules
if last_digit in [0, 3, 6, 9]:
    x_col, y_col = "X", "Y"
elif last_digit in [1, 4, 7]:
    x_col, y_col = "X", "Z"
else:  # 2, 5, 8
    x_col, y_col = "Y", "Z"

fig = plt.figure(figsize=(10, 8))

# Scatter
ax_scatter = fig.add_axes([0.1, 0.3, 0.65, 0.65])
ax_scatter.scatter(df[x_col], df[y_col], alpha=0.6)
ax_scatter.set_xlabel(x_col)
ax_scatter.set_ylabel(y_col)
ax_scatter.set_title(f"Scatter Plot of {x_col} vs {y_col}")

# Histogram for x
ax_hist_x = fig.add_axes([0.1, 0.1, 0.65, 0.15])
ax_hist_x.hist(df[x_col], bins=30)
ax_hist_x.set_xlabel(f"{x_col} (Distribution)")
ax_hist_x.set_ylabel("Count")

# Histogram for y
ax_hist_y = fig.add_axes([0.78, 0.3, 0.17, 0.65])
ax_hist_y.hist(df[y_col], bins=30, orientation="horizontal")
ax_hist_y.set_xlabel("Count")
ax_hist_y.set_ylabel(f"{y_col} (Distribution)")

plt.savefig("DMV302T1a.png", dpi=300)
plt.close()
