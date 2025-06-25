#!/usr/bin/env python3

import pandas as pd
import numpy as np

def special_missing_values():
    df = pd.read_csv("src/UK-top40-1964-1-2.tsv", delimiter="\t")
    df["LW"].replace(["New", "Re"], np.nan, inplace=True)
    return df[df["Pos"] > df["LW"].astype({"LW": float})]

def main():
    special_missing_values()

if __name__ == "__main__":
    main()
