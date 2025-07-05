#!/usr/bin/env python3

from collections import Counter
import urllib.request
from lxml import etree

import numpy as np

from sklearn import model_selection
from sklearn.model_selection import cross_val_score
from sklearn.naive_bayes import MultinomialNB


alphabet="abcdefghijklmnopqrstuvwxyzäö-"
alphabet_set = set(alphabet)

# Returns a list of Finnish words
def load_finnish():
    finnish_url="https://www.cs.helsinki.fi/u/jttoivon/dap/data/kotus-sanalista_v1/kotus-sanalista_v1.xml"
    filename="src/kotus-sanalista_v1.xml"
    load_from_net=False
    if load_from_net:
        with urllib.request.urlopen(finnish_url) as data:
            lines=[]
            for line in data:
                lines.append(line.decode('utf-8'))
        doc="".join(lines)
    else:
        with open(filename, "rb") as data:
            doc=data.read()
    tree = etree.XML(doc)
    s_elements = tree.xpath('/kotus-sanalista/st/s')
    return list(map(lambda s: s.text, s_elements))

def load_english():
    with open("src/words", encoding="utf-8") as data:
        lines=map(lambda s: s.rstrip(), data.readlines())
    return lines

def get_features(a):
    features = np.zeros((len(a), len(alphabet)), dtype=int)
    for line, word in enumerate(a):
        cnt = Counter(word)

        for idx, char in enumerate(alphabet):
            features[line, idx] = cnt[char]

    return features

def contains_valid_chars(s):
    return all([x in alphabet for x in s])

def get_features_and_labels():
    finnish = [
       x.lower() for x in load_finnish() 
       if all(x in alphabet for x in x.lower())
    ]
    english = [
       x.lower() for x in load_english() 
       if (x[0].islower() and all(x in alphabet for x in x.lower()))
    ]

    features = get_features(np.array(finnish + english))

    return features, np.array([0] * len(finnish) + [1] * len(english))


def word_classification():
    X, y = get_features_and_labels()
    model = MultinomialNB()
    kf = model_selection.KFold(n_splits=5, shuffle=True, random_state=0)
    return cross_val_score(model, X, y, cv=kf)

def main():
    print("Accuracy scores are:", word_classification())

if __name__ == "__main__":
    main()
