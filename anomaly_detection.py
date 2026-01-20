import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data.csv")

# Calculate statistical thresholds
mean = df['value'].mean()
std = df['value'].std()

upper_limit = mean + 3 * std
lower_limit = mean - 3 * std

# Detect anomalies
df['anomaly'] = (df['value'] > upper_limit) | (df['value'] < lower_limit)

# Print anomalies
print("Detected Anomalies:")
print(df[df['anomaly']])

# Plot results
# plt.figure()
# plt.plot(df['value'])
# plt.scatter(df[df['anomaly']].index, df[df['anomaly']]['value'])
# plt.title("Anomaly Detection using Statistical Thresholds")
# plt.show()
plt.figure(figsize=(10,5))
plt.plot(df['value'], label='Values', color='blue', marker='o')
plt.scatter(df[df['anomaly']].index, df[df['anomaly']]['value'], color='red', label='Anomalies', s=100)
plt.title("Anomaly Detection using Statistical Thresholds", fontsize=14)
plt.xlabel("Index")
plt.ylabel("Value")
plt.grid(True)
plt.legend()
plt.show()
plt.savefig("anomaly_detection_plot.png")