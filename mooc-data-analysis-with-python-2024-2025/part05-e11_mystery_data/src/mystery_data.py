#!/usr/bin/env python3

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

def mystery_data():
    df = pd.read_csv("src/mystery_data.tsv", delimiter="\t")
    sampl1 = df["X1"]
    sampl2 = df["X2"]
    sampl3 = df["X3"]
    sampl4 = df["X4"]
    sampl5 = df["X5"]
    y = df["Y"]

    model = LinearRegression(fit_intercept=False)
    x = np.vstack([sampl1, sampl2, sampl3, sampl4, sampl5]).T
    model.fit(x, y)

    return model.coef_

def main():
    coefficients = mystery_data()
    for i, coef in enumerate(coefficients, 1):
        print(f"Coefficient of X{i}: {coef}")
    
if __name__ == "__main__":
    main()
