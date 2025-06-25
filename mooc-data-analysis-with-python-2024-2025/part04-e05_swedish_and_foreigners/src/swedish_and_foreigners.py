#!/usr/bin/env python3

import pandas as pd

def swedish_and_foreigners():
    df = pd.read_csv("src/municipal.tsv", delimiter="\t", index_col='Region 2018')
    minucipals = df["Akaa":"Äänekoski"]
    minucipals = minucipals[
        (minucipals["Share of Swedish-speakers of the population, %"] > 5) & 
        (minucipals["Share of foreign citizens of the population, %"] > 5)
    ]

    return minucipals[["Population", "Share of Swedish-speakers of the population, %", "Share of foreign citizens of the population, %"]]

def main():
    swedish_and_foreigners()

if __name__ == "__main__":
    main()
