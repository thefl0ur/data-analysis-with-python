#!/usr/bin/env python3

import gzip

import numpy as np

from sklearn import metrics
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split


def load(path, fraction):
    with gzip.open(path, "rb") as archive:
        data = [x for x in archive]

    target_size = int((len(data) * (fraction *100))/100)
    return data[0:target_size]

def spam_detection(random_state=0, fraction=0.1):
    non_spam = load("src/ham.txt.gz", fraction)
    spam = load("src/spam.txt.gz", fraction)

    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(non_spam + spam)
    y = np.array([0]*len(non_spam) + [1] * len(spam))

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=random_state
    )

    model = MultinomialNB()
    model.fit(X_train, y_train)

    y_fitted = model.predict(X_test)
    accuracy = metrics.accuracy_score(y_fitted, y_test)

    return accuracy, len(y_test), (y_test != y_fitted).sum()

def main():
    accuracy, total, misclassified = spam_detection()
    print("Accuracy score:", accuracy)
    print(f"{misclassified} messages miclassified out of {total}")

if __name__ == "__main__":
    main()
