#!/usr/bin/env python3

import pandas as pd

def inverse_series(s1: pd.Series):
    return pd.Series(s1.index, s1.values)

def main():
    s1 = pd.Series([1, 2, 3], index=['a', 'b', 'c'])
    res = inverse_series(s1)
    print(res)

if __name__ == "__main__":
    main()
