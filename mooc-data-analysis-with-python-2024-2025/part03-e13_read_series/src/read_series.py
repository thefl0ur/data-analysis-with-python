#!/usr/bin/env python3

import pandas as pd

def read_series():
    data_values = []
    idx_values = []
    while True:
        data = input()
        if not data:
            break
        try:
            idx, value = tuple(data.split())
        except Exception:
            raise 

        data_values.append(value)
        idx_values.append(idx)

    return pd.Series(data_values, index=idx_values, dtype=object)

def main() -> None:
    read_series()
        

if __name__ == "__main__":
    main()
