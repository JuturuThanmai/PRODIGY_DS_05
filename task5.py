import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("accidents.csv")

# Weather condition analysis
weather_counts = df["Weather_Condition"].value_counts()

plt.figure(figsize=(8,5))
weather_counts.plot(kind="bar")

plt.title("Accidents by Weather Condition")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")

plt.tight_layout()
plt.savefig("weather_analysis.png")
plt.show()

print("Task 05 Completed Successfully!")