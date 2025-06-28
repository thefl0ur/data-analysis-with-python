#!/usr/bin/env python3

import pandas as pd
from sklearn import linear_model

day_of_week ={
    "ma": "Mon",
    "ti": "Tue",
    "ke": "Wed",
    "to": "Thu",
    "pe": "Fri",
    "la": "Sat",
    "su": "Sun",
}

month = {
    "tammi": 1,
    "helmi": 2,
    "maalis": 3,
    "huhti": 4,
    "touko": 5,
    "kesä": 6,
    "heinä": 7,
    "elo": 8,
    "syys": 9,
    "loka": 10,
    "marras": 11,
    "joulu": 12,
}


def _load_cycles():
    df = pd.read_csv("src/Helsingin_pyorailijamaarat.csv", delimiter=';')
    df.dropna(how='all', inplace=True)
    df.dropna(how='all', axis=1, inplace=True)

    dates = df['Päivämäärä'].str.split(expand=True)
    dates[0] = dates[0].map(day_of_week)
    dates[1] = dates[1].astype(int)
    dates[2] = dates[2].map(month)
    dates[3] = dates[3].astype(int)
    dates[4] = dates[4].map(lambda x: int(x.split(":")[0]))
    dates.columns=["Weekday", "Day", "Month", "Year", "Hour"]
    df.drop("Päivämäärä", axis=1, inplace=True)

    return pd.concat([dates, df], axis=1)

def _load_weather():
    df = pd.read_csv("src/kumpula-weather-2017.csv", delimiter=',')
    return df

def cycling_weather_continues(station):
    weather = _load_weather()
    df = _load_cycles()

    daily_counts = df[df["Year"] == 2017].groupby(["Month", "Day"])[station].sum().reset_index()
    merged_df = pd.merge(daily_counts, weather, left_on=["Day", "Month"], right_on=["d", "m"]).ffill()

    X = merged_df.loc[:, ["Precipitation amount (mm)", "Snow depth (cm)", "Air temperature (degC)"]]
    Y = merged_df.loc[:, station]

    model = linear_model.LinearRegression(fit_intercept=True)
    model.fit(X, Y)
    r2 = model.score(X, Y)

    return model.coef_, r2
    
def main():
    station = "Merikannontie"
    intercept, score = cycling_weather_continues(station)
    print(f"Measuring station: {station}")
    print(f"Regression coefficient for variable 'precipitation': {intercept[0]:.1f}")
    print(f"Regression coefficient for variable 'snow depth': {intercept[1]:.1f}")
    print(f"Regression coefficient for variable 'temperature': {intercept[2]:.1f}")
    print(f"Score: {score:.2f}")

if __name__ == "__main__":
    main()
