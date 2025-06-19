#!/usr/bin/env python3

from functools import reduce

import numpy as np

def matrix_power(matrix, N):
    if N == 0:
        return np.eye(matrix.shape[0])
    if N < 0:
        matrix = np.linalg.inv(matrix)

    return np.array(reduce(lambda x, y: x@y, [matrix for _ in range(abs(N))]))

def main():
    matrix_power(np.array([[1,2], [3,4]]), -0)

if __name__ == "__main__":
    main()
