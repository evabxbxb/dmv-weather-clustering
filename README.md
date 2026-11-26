# Weather Data Visualisation and K-Means Clustering

University coursework (DMV302) in Python. It covers exploratory visualisation and K-Means clustering on two datasets: a 1,000-row three-dimensional dataset, and one year of daily weather data (365 days, 1 July 2014 to 30 June 2015).

## What's in this repo

| File | Purpose |
|---|---|
| `DMV302T1a.py` | Task 1a: scatter plot of two variables with marginal histograms |
| `DMV302T1b.py` | Task 1b: 3D K-Means clustering (k = 3) |
| `DMV302T2.py` | Task 2: four visualisations of the daily weather data, including K-Means clustering |
| `DMVA3T1.csv`, `DMVA3T2.csv` | Input data (no header row) |
| `*.png` | Output charts |

## Tech
Python, pandas, Matplotlib, Seaborn, scikit-learn (KMeans)

## How to run
```
pip install -r requirements.txt
python DMV302T1a.py
python DMV302T1b.py
python DMV302T2.py
```
Run the scripts from the repo folder, because they read the CSV files by relative path.

## What I did
- Loaded headerless CSV files and assigned column names (11 columns for the weather data), then converted dates to datetime.
- Built a multi-line time-series chart, a rainfall vs historical average chart, and a temperature anomaly chart.
- Applied K-Means (k = 3, scikit-learn) to the 3D dataset and to the weather data (average temperature and rainfall).

## Findings

### Task 1: 3D dataset (1,000 rows, X/Y/Z each between -100 and 100)
- K-Means with k = 3 gave three clusters of similar size (343, 322 and 335 points).
- Cluster centres (approx. X, Y, Z): (-59, 11, 0.5), (30, -59, 7), (43, 51, -6). They are separated mainly along the X and Y axes, while Z is close to 0 in all three.

### Task 2: Daily weather data
- **Seasonal pattern:** average temperature ranged from 2 to 81 (hottest day 25 Aug 2014, coldest 19 Feb 2015). The warm, cold, warm pattern fits a northern-hemisphere year.
- **No record extremes:** on no day did the maximum exceed the historical high, or the minimum fall below the historical low.
- **Rainfall:** 141 of 365 days had measurable rain. Total rainfall was 38.6, against a historical-average total of 42.4 (about 9% lower), so the year was slightly drier than normal rather than dramatically so. The heaviest single day was 1.91.
- **Temperature vs a typical day:** comparing each day's average temperature with the midpoint of the historical average min and max, the mean difference was -1.8 degrees (155 warmer days, 199 cooler). The coldest months relative to normal were February (-11.7) and November (-7.5), and the warmest were May (+4.3) and December (+1.9).
- **Clusters (K-Means, k = 3, on average temperature and rainfall):**

| Cluster | Days | Avg temp range | Mean rainfall |
|---|---|---|---|
| 0 (cold) | 92 | 2 to 35 | 0.04 |
| 1 (warm) | 155 | 60 to 81 | 0.15 |
| 2 (mild) | 118 | 36 to 59 | 0.10 |

  The clusters divide days almost entirely by temperature. Warm days had the highest average rainfall, so the data does not support calling them "dry".

![Temperature trends](DMV302_T2_temp_trends.png)
![Clusters](DMV302_T2_clusters.png)

## Limitations
- The dataset does not state its units. The values look like Fahrenheit and inches, but the chart labels in my original scripts say °C and mm, which is wrong. I report the numbers above without units for that reason.
- The original anomaly chart compares average temperature with the historical average maximum. This makes most days look cold by construction. The findings above use the midpoint of the historical average min and max instead.
- Features were not scaled before K-Means, so temperature (a range of about 80) dominates rainfall (a range of about 2).
- I did not test other values of k (for example with the elbow method or silhouette score), so k = 3 was assumed rather than evaluated.
- This is descriptive analysis. It does not include predictive models or a train/test evaluation.

## What I learned
Cleaning data with no header, choosing charts to match the question, and noticing that a chart's baseline can drive its conclusion. [Edit this in your own words.]