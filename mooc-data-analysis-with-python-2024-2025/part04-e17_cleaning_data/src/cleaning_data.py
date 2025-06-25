#!/usr/bin/env python3

import pandas as pd
import numpy as np

def clean_names(name):
    splited = name.split(' ')
    if splited[0].endswith(","):
        splited[0] = splited[0][:-1]
        splited[0], splited[1] = splited[1], splited[0]
        
    return " ".join(list(map(lambda x: x.capitalize(), list(splited))))

def cleaning_data():
    df = pd.read_csv("src/presidents.tsv", delimiter="\t")
    
    df["President"] = df["President"].map(clean_names)

    df["Start"].replace("2017 Jan", 2017,inplace=True)
    df["Start"] = df["Start"].astype(int)
    
    df["Last"] = pd.to_numeric(df["Last"], errors="coerce")
    
    df["Seasons"].replace("two", 2, inplace=True)
    df["Seasons"] = df["Seasons"].astype(int)

    df["Vice-president"] = df["Vice-president"].map(clean_names)

    return df

def main():
    data = cleaning_data()
    print(data)

if __name__ == "__main__":
    main()
