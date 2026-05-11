import requests
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

url = "https://api.worldbank.org/v2/country/IND/indicator/SP.POP.TOTL?format=json"

data = requests.get(url).json()[1]

years = []
population = []

for item in data[:25]:

    if item["value"]:

        years.append(int(item["date"]))
        population.append(item["value"])

years.reverse()
population.reverse()

X = np.array(years).reshape(-1,1)
y = np.array(population)

model = LinearRegression()

model.fit(X,y)

future_years = np.array(
    [2026,2027,2028,2029,2030]
).reshape(-1,1)

predictions = model.predict(future_years)

plt.figure(figsize=(12,6))

plt.plot(years,population,label="Real Data")

plt.plot(
    future_years,
    predictions,
    linestyle="dashed",
    label="Predictions"
)

plt.legend()

plt.title("India Population Prediction")

plt.savefig("prediction.png")