#!/usr/bin/env python3

import numpy as np

def first_half_second_half(vec):
    m = int(vec.shape[1] / 2)
    return vec[np.sum(vec[:,:m], axis=1) > np.sum(vec[:,m:], axis=1)]

def main():
    n=10
    vec = np.array([[1, 3, 4, 2], [2, 2, 1, 2]])
    first_half_second_half(vec)
if __name__ == "__main__":
    main()
