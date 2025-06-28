#!/usr/bin/env python3

import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

def fit_line(x, y):
    model=LinearRegression(fit_intercept=True)
    model.fit(x[:,np.newaxis], y)
    return model.coef_[0] , model.intercept_

def main():
    x=np.array([1,2,3])
    y=np.array([1,2.5,3]) + 1
    slope, intercept = fit_line(x, y)
    print(f"Slope: {slope}")
    print(f"Intercept: {intercept}")
    
    plt.scatter(x, y, color="black")
    plt.plot(intercept + slope * x)
    print(intercept + slope * x)
    plt.show()

if __name__ == "__main__":
    main()
