from flask import Flask, render_template
import requests
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

countries = {
    "India": "IND",
    "China": "CHN",
    "USA": "USA",
    "Japan": "JPN"
}


def fetch_indicator(country_code, indicator):

    url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator}?format=json"

    response = requests.get(url)

    data = response.json()[1]

    years = []
    values = []

    for item in data[:20]:

        if item["value"] is not None:

            years.append(int(item["date"]))
            values.append(item["value"])

    years.reverse()
    values.reverse()

    return years, values


@app.route("/")
def dashboard():

    population_data = {}

    # POPULATION DATA
    for country, code in countries.items():

        years, population = fetch_indicator(
            code,
            "SP.POP.TOTL"
        )

        # AI FORECASTING
        X = np.array(years).reshape(-1, 1)
        y = np.array(population)

        model = LinearRegression()

        model.fit(X, y)

        future_years = [2024, 2025, 2026, 2027, 2028]

        future_X = np.array(future_years).reshape(-1, 1)

        predictions = model.predict(future_X)

        all_years = years + future_years
        all_population = population + list(predictions)

        population_data[country] = {
            "years": all_years,
            "population": [int(x) for x in all_population]
        }

    # INDIA BIRTH RATE
    birth_years, birth_rate = fetch_indicator(
        "IND",
        "SP.DYN.CBRT.IN"
    )

    # INDIA DEATH RATE
    death_years, death_rate = fetch_indicator(
        "IND",
        "SP.DYN.CDRT.IN"
    )

    # HUMAN DIGNITY ANALYTICS
    dignity_labels = [
        "Housing Crisis",
        "Pollution",
        "Unemployment",
        "Food Stress",
        "Traffic",
        "Resource Pressure"
    ]

    dignity_values = [85, 90, 75, 80, 95, 88]

    return render_template(
        "index.html",

        population_data=population_data,

        birth_years=birth_years,
        birth_rate=birth_rate,

        death_years=death_years,
        death_rate=death_rate,

        dignity_labels=dignity_labels,
        dignity_values=dignity_values
    )


if __name__ == "__main__":
    app.run(debug=True)