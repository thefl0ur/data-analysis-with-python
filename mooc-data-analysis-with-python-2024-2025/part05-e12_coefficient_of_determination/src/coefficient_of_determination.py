#!/usr/bin/env python3

import pandas as pd
from sklearn import linear_model


def coefficient_of_determination():
    def _get_score(x):
        if len(x.shape) == 1:
            x = x.to_frame()
        model.fit(x, df.loc[:, "Y"])
        return model.score(x, df.loc[:, "Y"])

    df = pd.read_csv("src/mystery_data.tsv", delimiter="\t")

    data = [df.loc[:, "X1":"X5"]]
    data.extend([df.loc[:, f"X{x}"] for x in range(1, 6)])

    model = linear_model.LinearRegression(fit_intercept=True)
    return [_get_score(x) for x in data]

def main():
    results = coefficient_of_determination()

    print(f"R2-score with feature(s) X: {results[0]}")
    for x in range(1, 6):
        print(f"R2-score with feature(s) X{x}: {results[x]}")

if __name__ == "__main__":
    main()
