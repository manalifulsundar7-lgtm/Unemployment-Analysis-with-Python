import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("ggplot")
df = pd.read_csv("Unemployment in India.csv")

print(df.head())
print("="*50)
print("Dataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())
df.columns = [
    "Region",
    "Date",
    "Frequency",
    "Estimated Unemployment Rate",
    "Estimated Employed",
    "Estimated Labour Participation Rate",
    "Area"
]
df["Date"] = pd.to_datetime(df["Date"])
print(df.describe())
plt.figure(figsize=(12,6))

region_avg = df.groupby("Region")["Estimated Unemployment Rate"].mean().sort_values()

region_avg.plot(kind="barh")

plt.title("Average Unemployment Rate by Region")
plt.xlabel("Average Unemployment Rate")
plt.ylabel("Region")

plt.show()