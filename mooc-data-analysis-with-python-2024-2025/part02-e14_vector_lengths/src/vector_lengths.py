#!/usr/bin/env python3

import numpy as np
#import scipy.linalg

def vector_lengths(vec):
    return np.sqrt(np.sum(vec**2, axis=1))

def main():
    np.random.seed(9)
    b=np.random.randint(0, 10, (3,4))
    vector_lengths(b)

if __name__ == "__main__":
    main()
