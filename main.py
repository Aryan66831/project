import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data.csv")

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Basic info
print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

# Visualization
df.groupby("Region")["Sales"].sum().plot(kind="bar")
plt.title("Sales by Region")
plt.show()
