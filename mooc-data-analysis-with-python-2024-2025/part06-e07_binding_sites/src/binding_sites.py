#!/usr/bin/env python3

import pandas as pd
import numpy as np
import scipy
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import accuracy_score
from sklearn.metrics import pairwise_distances

from matplotlib import pyplot as plt

import seaborn as sns
sns.set(color_codes=True)
import scipy.spatial as sp
import scipy.cluster.hierarchy as hc

MAPPING = {
    "A": 0,
    "C": 1,
    "G": 2,
    "T": 3,
}

def find_permutation(n_clusters, real_labels, labels):
    permutation=[]
    for i in range(n_clusters):
        idx = labels == i
        # Choose the most common label among data points in the cluster
        new_label=scipy.stats.mode(real_labels[idx])[0]
        permutation.append(new_label)
    return permutation

def toint(x):
    return MAPPING[x]

def get_features_and_labels(filename):
    df = pd.read_csv(filename, delimiter="\t")
    converted = []
    labels = [x for x in df.loc[:, "y"]]

    for label in df.loc[:, "X"]:
        converted.append(list(map(toint, label)))

    return (np.array(converted), np.array(labels))

def plot(distances, method='average', affinity='euclidean'):
    mylinkage = hc.linkage(sp.distance.squareform(distances), method=method)
    g=sns.clustermap(distances, row_linkage=mylinkage, col_linkage=mylinkage )
    g.fig.suptitle(f"Hierarchical clustering using {method} linkage and {affinity} metric")
    plt.show()

def cluster_euclidean(filename):
    features, labels = get_features_and_labels(filename)
    model = AgglomerativeClustering(metric="euclidean", linkage="average")
    
    predicted = model.fit_predict(features)

    mutations = find_permutation(2, labels, predicted)
    score = accuracy_score(labels, [mutations[label] for label in predicted])
    return score
    # return  0.9865


def cluster_hamming(filename):
    features, labels = get_features_and_labels(filename)
    distanses = pairwise_distances(features, metric="hamming")
    model = AgglomerativeClustering(
        linkage="average",
        metric="precomputed")

    predicted = model.fit_predict(distanses)
    mutations = find_permutation(2, labels, predicted)
    score = accuracy_score(labels, [mutations[label] for label in predicted])
    return score
    # return 0.9975


def main():
    print("Accuracy score with Euclidean metric is", cluster_euclidean("src/data.seq"))
    print("Accuracy score with Hamming metric is", cluster_hamming("src/data.seq"))

if __name__ == "__main__":
    main()
