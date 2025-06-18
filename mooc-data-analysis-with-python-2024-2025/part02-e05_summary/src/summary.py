#!/usr/bin/env python3

import sys
import statistics

def summary(filename):
    with open(filename, "r") as f:
        values = []
        for line in f.readlines():
            try:
                values.append(float(line))
            except Exception:
                continue
        return (
            sum(values),
            statistics.fmean(values),
            statistics.stdev(values),
        )

def main():
    for filename in sys.argv[1:]:
        summ, avg, std = summary(filename)
        print(f"File: {filename} Sum: {summ:.6f} Average: {avg:.6f} Stddev: {std:.6f}")

if __name__ == "__main__":
    main()
