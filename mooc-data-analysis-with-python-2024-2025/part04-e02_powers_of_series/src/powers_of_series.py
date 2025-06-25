#!/usr/bin/env python3

import pandas as pd
import numpy as np

def powers_of_series(series, power):
    data = series.values.reshape(series.values.shape[0], 1)
    cols = [1]
    for i in range(2, power+1):
        data = np.concatenate((data, (data[:,0]**i)[:, np.newaxis]), axis=1)
        cols.append(i)

    return pd.DataFrame(
        data,
        columns=cols,
        index=series.index,
    )
    
def main():
    s = pd.Series([1,2,3,4,5,6,7], index=list("abcdefg"))
    print(powers_of_series(s, 3))
    
if __name__ == "__main__":
    main()
