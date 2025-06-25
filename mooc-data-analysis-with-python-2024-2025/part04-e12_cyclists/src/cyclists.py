#!/usr/bin/env python3

import pandas as pd

def cyclists():
    df = pd.read_csv("src/Helsingin_pyorailijamaarat.csv", delimiter=';')
    df.dropna(how='all', inplace=True)
    df.dropna(how='all', axis=1, inplace=True)
    return df


def main():
    cyclists()
    
if __name__ == "__main__":
    main()
