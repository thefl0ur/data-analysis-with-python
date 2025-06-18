#!/usr/bin/env python3

import numpy as np
import scipy.linalg

def vector_angles(X, Y):
    return np.arccos(
        np.clip(
            np.sum(X*Y, axis=1) / 
            (
                np.sqrt(np.sum(X**2, axis=1)) * 
                np.sqrt(np.sum(Y**2, axis=1))
            ),
            a_min=-1.0, a_max=1.0
        )) * (180/np.pi)

def main():
    np.random.seed(9)
    A=np.array([[0,0,1], [-1,1,0]])
    B=np.array([[0,1,0], [1,1,0]])
    vector_angles(A, B)

if __name__ == "__main__":
    main()
