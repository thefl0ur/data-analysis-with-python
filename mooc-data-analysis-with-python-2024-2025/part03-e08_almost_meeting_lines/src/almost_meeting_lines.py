#!/usr/bin/python3

import numpy as np

def almost_meeting_lines(a1, b1, a2, b2):
    coefficients = np.array([[a1, -1],[a2, -1]])
    constants = np.array([-b1, -b2])

    rank_coefficients = np.linalg.matrix_rank(coefficients)
    rank_system = np.linalg.matrix_rank(np.concatenate((coefficients, constants.reshape(2, 1)), axis=1))
    
    if rank_system == rank_coefficients and rank_system == coefficients.shape[1]:
        return (np.linalg.solve(np.array(coefficients), np.array(constants)), True)
    else:
        return (np.linalg.lstsq(np.array(coefficients), np.array(constants))[0], False)


def main():
    a1=1
    b1=2
    a2=-1
    b2=0

    (x, y), exact = almost_meeting_lines(a1, b1, a2, b2)
    if exact:
        print(f"Lines meet at x={x} and y={y}")

    a1=a2=1
    b1=2
    b2=-2
    (x, y), exact = almost_meeting_lines(a1, b1, a1, b2)
    if exact:
        print(f"Lines meet at x={x} and y={y}")
    else:
        print(f"Closest point at x={x} and y={y}")

    a1=1
    b1=2
    (x, y), exact = almost_meeting_lines(a1, b1, a1, b1)
    if exact:
        print(f"Lines meet at x={x} and y={y}")
    else:
        print(f"Closest point at x={x} and y={y}")

    a1=1
    b1=2
    a2=1
    b2=1
    (x, y), exact = almost_meeting_lines(a1, b1, a2, b2)
    if exact:
        print(f"Lines meet at x={x} and y={y}")
    else:
        print(f"Closest point at x={x} and y={y}")

if __name__ == "__main__":
    main()
