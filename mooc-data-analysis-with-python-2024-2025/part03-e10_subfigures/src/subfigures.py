#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

def subfigures(arr):
    fix, xs = plt.subplots(1, 2)
    xs[0].plot(arr[:,0], arr[:,1], 'b-')
    xs[1].scatter(arr[:,0], arr[:,1], c=arr[:,2], s=arr[:,3])

    plt.show()

def main():
    arr = np.array([
        [2,4,6,7],
        [4,3,5,1],
        [1,2,3,4],
        [4,2,3,1]])
    subfigures(arr)

if __name__ == "__main__":
    main()
