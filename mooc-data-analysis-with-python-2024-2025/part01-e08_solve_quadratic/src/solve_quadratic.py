#!/usr/bin/env python3

import math

def solve_quadratic(a, b, c):
    # x = (-b +/- sqrt(b^ + 4ac)) / 2a
    res = [
        (-b + coeff * math.sqrt( math.pow(b, 2) - 4 * a * c))/(2*a)
        for coeff in [1, -1]
    ]
    return tuple(res)


def main():
    pass

if __name__ == "__main__":
    main()

