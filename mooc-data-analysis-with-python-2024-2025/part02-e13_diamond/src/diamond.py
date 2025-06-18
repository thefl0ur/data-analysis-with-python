#!/usr/bin/env python3

import numpy as np

def diamond(n):
    l3 = np.eye(n, dtype=int)
    l4 = l3[::-1,][:, 1:]
    bottom = np.concatenate((l3, l4), axis=1)
    top = bottom[::-1,][:-1,]
    return np.concatenate((top, bottom))

def main():
    print(diamond(3))

if __name__ == "__main__":
    main()
