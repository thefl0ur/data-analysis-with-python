#!/usr/bin/env python3

import pandas as pd
import numpy as np

def last_week():
    df = pd.read_csv("src/UK-top40-1964-1-2.tsv", delimiter="\t")

    # simple decreace
    df["WoC"] -= 1

    # drop invalid entries
    df["LW"] = pd.to_numeric(df["LW"].replace({"New": np.nan, "Re": np.nan}))
    df = df[~df['LW'].isnull()]

    # recalc - if 
    # Peak==Pos  >> cant tell is it new or already was sometime ago
    # Pos < LW >> LW was higher that now, con't know what was before that
    mask = df["Peak Pos"] == df["Pos"]
    mask2 = df["Pos"] < df["LW"]
    df.loc[mask & mask2, "Peak Pos"] = np.nan

    # copy values, sort and make them int to pass the test
    df["Pos"] = df["LW"]
    df.sort_values(by=["Pos"], inplace=True)
    df["Pos"] = df["Pos"].astype(int)

    # reindex, missing rows will be added
    df.index=df["Pos"]
    df = df.reindex(range(1,41))

    # set pos for all, despite the fact we don't know about entry
    df["Pos"] = range(1,41)
    
    # drop LW - we don't know
    df["LW"] = np.nan

    return df

def main():
    df = last_week()
    print("Shape: {}, {}".format(*df.shape))
    print("dtypes:", df.dtypes)
    print(df)


if __name__ == "__main__":
    main()
