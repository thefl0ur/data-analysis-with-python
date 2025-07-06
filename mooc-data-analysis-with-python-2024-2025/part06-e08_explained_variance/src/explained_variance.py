#!/usr/bin/env python3

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

def explained_variance():
    df = pd.read_csv("src/data.tsv", delimiter="\t")
    
    model=PCA()
    model.fit(df)

    return df.var(axis=0),  model.explained_variance_

def main():
    v, ev = explained_variance()
    print(sum(v), sum(ev))
    print(f"The variances are: {' '.join([f'{x:.3f}' for x in v])}")
    print(f"The explained variances after PCA are: {' '.join([f'{x:.3f}' for x in ev])}")

    summ = np.cumsum(ev)
    plt.plot(np.arange(1, 1 + len(ev)), summ)
    plt.show()

if __name__ == "__main__":
    main()
