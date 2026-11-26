# DMV302T2.py
# Task 2 – Weather Data Visualisation for 11-column dataset

import matplotlib
matplotlib.use("Agg")   # ensures PNGs save without needing a display

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
import os, sys

print("RUNNING PYTHON FROM:", sys.executable)
print("Working directory:", os.getcwd())

# ------------------------------------------
# 1. LOAD DATA (NO HEADER)
# ------------------------------------------

df = pd.read_csv("DMVA3T2.csv", header=None)

df.columns = [
    "date",             # 1
    "avg_temp",         # 2
    "min_temp",         # 3
    "max_temp",         # 4
    "hist_avg_min",     # 5
    "hist_avg_max",     # 6
    "hist_low_temp",    # 7
    "hist_high_temp",   # 8
    "rainfall",         # 9
    "hist_avg_rain",    # 10
    "hist_high_rain"    # 11
]

# Convert date column
df["date"] = pd.to_datetime(df["date"], dayfirst=True)

print(df.head())
print(df.columns)


# ------------------------------------------
# 2. VISUALISATION 1 — Temperature Trends
# ------------------------------------------

plt.figure(figsize=(12, 6))
plt.plot(df["date"], df["avg_temp"], label="Actual Avg Temp", linewidth=2)
plt.plot(df["date"], df["max_temp"], label="Actual Max Temp", alpha=0.7)
plt.plot(df["date"], df["min_temp"], label="Actual Min Temp", alpha=0.7)
plt.plot(df["date"], df["hist_high_temp"], label="Historical High Temp", linestyle="--")
plt.plot(df["date"], df["hist_low_temp"], label="Historical Low Temp", linestyle="--")

plt.title("Daily Temperature Trends")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.tight_layout()
plt.savefig("DMV302_T2_temp_trends.png", dpi=300)
plt.close()

print("Saved: DMV302_T2_temp_trends.png")


# ------------------------------------------
# 3. VISUALISATION 2 — Rainfall vs Historical Average
# ------------------------------------------

plt.figure(figsize=(12, 6))
plt.bar(df["date"], df["rainfall"], label="Actual Rainfall")
plt.plot(df["date"], df["hist_avg_rain"], label="Historical Avg Rainfall",
         color="red", linewidth=2)

plt.title("Rainfall vs Historical Average")
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")
plt.legend()
plt.tight_layout()
plt.savefig("DMV302_T2_rainfall_compare.png", dpi=300)
plt.close()

print("Saved: DMV302_T2_rainfall_compare.png")


# ------------------------------------------
# 4. VISUALISATION 3 — Temperature Anomaly (Actual Avg vs Historical Avg Max)
# ------------------------------------------

import matplotlib.dates as mdates

df["temp_anomaly"] = df["avg_temp"] - df["hist_avg_max"]

plt.figure(figsize=(14, 6))
sns.barplot(x=df["date"], y=df["temp_anomaly"], color="gray")

# Zero line
plt.axhline(0, color="black", linewidth=1)

plt.title("Temperature Anomaly (Actual Avg Temp vs Historical Avg Max)")
plt.xlabel("Date")
plt.ylabel("Anomaly (°C)")

# ---- FIX DATE CLUTTER ----
ax = plt.gca()

# Show every 7th real date value (weekly)
tick_positions = df.index[::7]     # index positions (0, 7, 14, 21…)
tick_labels = df["date"].dt.strftime("%d-%m-%Y")[::7]  # real CSV dates

ax.set_xticks(tick_positions)
ax.set_xticklabels(tick_labels, rotation=45, fontsize=7)

plt.tight_layout()
plt.savefig("DMV302_T2_temp_anomaly.png", dpi=300)
plt.close()

print("Saved: DMV302_T2_temp_anomaly.png with REAL DATES")


# ------------------------------------------
# 5. VISUALISATION 4 — KMeans Clustering (Avg Temp + Rainfall)
# ------------------------------------------

X = df[["avg_temp", "rainfall"]]

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X)

plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=df,
    x="avg_temp",
    y="rainfall",
    hue="cluster",
    palette="Set2",
    s=60
)

plt.title("Weather Pattern Clusters (KMeans)")
plt.xlabel("Average Temperature (°C)")
plt.ylabel("Rainfall (mm)")
plt.tight_layout()
plt.savefig("DMV302_T2_clusters.png", dpi=300)
plt.close()

print("Saved: DMV302_T2_clusters.png")

print("\nAll Task 2 visualisations generated successfully.")
