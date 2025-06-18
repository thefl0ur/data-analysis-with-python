#!/usr/bin/env python3

import numpy as np

def get_row_vectors(arr):
    return [x[np.newaxis, :] for x in arr]

def get_column_vectors(arr):
    return [x[:, np.newaxis ] for x in arr.transpose()]

def main():
    np.random.seed(0)
    arr=np.random.randint(0,10, (4,4))
    print("a:", arr)
    print("Row vectors:", get_row_vectors(arr))
    print("Column vectors:", get_column_vectors(arr))

if __name__ == "__main__":
    main()
