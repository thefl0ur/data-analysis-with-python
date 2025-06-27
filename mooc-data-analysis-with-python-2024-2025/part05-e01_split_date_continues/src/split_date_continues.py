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


def split_date(df):
    dates = df['Päivämäärä'].str.split(expand=True)

    dates[0] = dates[0].map(day_of_week)
    dates[1] = dates[1].astype(int)
    dates[2] = dates[2].map(month)
    dates[3] = dates[3].astype(int)
    dates[4] = dates[4].map(lambda x: int(x.split(":")[0]))
    
    dates.columns=["Weekday", "Day", "Month", "Year", "Hour"]

    return dates

def split_date_continues():
    df = pd.read_csv("src/Helsingin_pyorailijamaarat.csv", delimiter=';')
    df.dropna(how='all', inplace=True)
    df.dropna(how='all', axis=1, inplace=True)
    
    dates = split_date(df)

    df.drop("Päivämäärä", axis=1, inplace=True)

    return pd.concat([dates, df], axis=1)

def main():
    df = split_date_continues()
    print("Shape:", df.shape)
    print("Column names:\n", df.columns)
    print(df.head())


if __name__ == "__main__":
    main()
