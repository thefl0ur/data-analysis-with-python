#!/usr/bin/env python3

import pandas as pd
import numpy as np
import scipy

from sklearn.cluster import DBSCAN
from sklearn.metrics import accuracy_score

def find_permutation(n_clusters, real_labels, labels):
    permutation=[]
    for i in range(n_clusters):
        idx = labels == i
        # Choose the most common label among data points in the cluster
        new_label=scipy.stats.mode(real_labels[idx])[0]
        permutation.append(new_label)
    return permutation

def nonconvex_clusters():
    df = pd.read_csv("src/data.tsv", delimiter='\t')
    X = df.loc[:, "X1":"X2"]
    y = df.loc[:, "y"]

    results = []
    for eps in np.arange(0.05, 0.2, 0.05):
        model = DBSCAN(eps=eps)
        model.fit(X)

        clusters = max(model.labels_) + 1
        outliers = len([x for x  in model.labels_ if x == -1])
        
        idx = model.labels_ == -1
        score = (
            np.nan
            if clusters != len(y.unique()) else
            accuracy_score(y[~idx], model.labels_[~idx])
        )

        results.append([eps, score, clusters, outliers])

    return pd.DataFrame(
        np.array(results),
        columns=["eps", "Score", "Clusters", "Outliers"]
    )

def main():
    print(nonconvex_clusters())

if __name__ == "__main__":
    main()
