#!/usr/bin/env python3

import numpy as np

def column_comparison(vec):
    return vec[vec[:,1] > vec[:,-2]]
    
def main():
    vec=np.random.randint(0,10, (4,5))

if __name__ == "__main__":
    main()
