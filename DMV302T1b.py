# DMV302T1b.py
# 3D KMeans clustering using DMVA3T1.csv

import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from sklearn.cluster import KMeans

# Load same dataset with NO HEADER
df = pd.read_csv("DMVA3T1.csv", header=None)
df.columns = ["X", "Y", "Z"]

# KMeans clustering with k=3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(df[["X", "Y", "Z"]])

colors = ["red", "green", "blue"]

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection="3d")

for i in range(3):
    pts = df[df["cluster"] == i]
    ax.scatter(
        pts["X"], pts["Y"], pts["Z"],
        s=30, alpha=0.75,
        color=colors[i],
        label=f"Cluster {i+1}"
    )

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D KMeans Clustering of DMVA3T1.csv (k = 3)")
ax.legend()

plt.savefig("DMV302T1b.png", dpi=300)
plt.close()
