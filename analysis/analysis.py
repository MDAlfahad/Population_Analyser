import requests
import pandas as pd
import matplotlib.pyplot as plt

# API URL
url = "https://api.worldbank.org/v2/country/IND/indicator/SP.POP.TOTL?format=json"

response = requests.get(url)

data = response.json()[1]

years = []
population = []

# Extract data
for item in data[:15]:

    if item["value"] is not None:

        years.append(item["date"])
        population.append(item["value"])

# Reverse data
years.reverse()
population.reverse()

# Create DataFrame
df = pd.DataFrame({
    "Year": years,
    "Population": population
})

print(df)

# Plot chart
plt.figure(figsize=(12,6))

plt.plot(
    df["Year"],
    df["Population"],
    marker='o',
    linewidth=3
)

plt.xticks(rotation=45)

plt.title("India Population Growth")
plt.xlabel("Year")
plt.ylabel("Population")

plt.tight_layout()

# Save chart
plt.savefig("../static/charts/india_population.png")

print("Chart Generated")