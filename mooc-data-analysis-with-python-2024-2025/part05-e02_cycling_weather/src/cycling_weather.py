#!/usr/bin/env python3

import pandas as pd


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

def cycling_weather():
    cycles_data = _load_cycles()
    weather_data = _load_weather()

    merged = pd.merge(cycles_data, weather_data, left_on=["Day", "Month", "Year"], right_on=["d", "m", "Year"])
    merged.drop(["d", "m", "Time", "Time zone"], axis=1, inplace=True)

    return merged

def main():
    print(cycling_weather().head())

if __name__ == "__main__":
    main()
