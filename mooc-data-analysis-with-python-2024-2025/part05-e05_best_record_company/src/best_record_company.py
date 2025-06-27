#!/usr/bin/env python3

import pandas as pd

def best_record_company():
    df = pd.read_csv("src/UK-top40-1964-1-2.tsv", delimiter="\t")
    best = df.groupby("Publisher").sum("WoC").sort_values(["WoC"], ascending=False).index[0]
    return df[df["Publisher"] == best]

def main():
    best_record_company()
    

if __name__ == "__main__":
    main()
