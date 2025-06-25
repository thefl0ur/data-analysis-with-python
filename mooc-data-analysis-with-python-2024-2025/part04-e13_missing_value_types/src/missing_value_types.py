#!/usr/bin/env python3

import pandas as pd
import numpy as np

def missing_value_types():
    df = pd.DataFrame(
        [
            [np.nan, None],
            [1917, "Niinistö"],
            [1776, "Trump"],
            [1523, None],
            [np.nan, "Steinmeier"],
            [1992, "Putin"],
        ],
        columns=["Year of independence", "President"],
        index=["United Kingdom", "Finland", "USA", "Sweden", "Germany", "Russia"]
    )
    return df
               
def main():
    df = missing_value_types()
    print(df)

if __name__ == "__main__":
    main()
