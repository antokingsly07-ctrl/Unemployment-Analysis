import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Unemployment in India.csv")

# Clean data
df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")

# Monthly unemployment trend
monthly = df.groupby(df["Date"].dt.to_period("M"))[
    "Estimated Unemployment Rate (%)"
].mean()

# Plot
plt.figure(figsize=(10,5))
monthly.plot(marker='o')
plt.title("Monthly Average Unemployment Rate in India")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.show()

