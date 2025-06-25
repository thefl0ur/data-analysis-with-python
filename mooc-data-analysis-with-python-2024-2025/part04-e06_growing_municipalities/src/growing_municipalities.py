#!/usr/bin/env python3

import pandas as pd

def growing_municipalities(df):
    total = len(df)
    increasing = len(df[df['Population change from the previous year, %'] > 0])
    return increasing/total

def main():
    df = pd.read_csv("src/municipal.tsv", delimiter="\t", index_col='Region 2018')
    minucipals = df["Akaa":"Äänekoski"]
    percent = growing_municipalities(minucipals)
    print(f"Proportion of growing municipalities: {percent*100:.1f}%")

if __name__ == "__main__":
    main()
