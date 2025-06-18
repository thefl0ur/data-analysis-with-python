#!/usr/bin/env python3


def main():
    table = [
        [f"{x*y}".rjust(2) for x in range(1, 11)] for y in range(1, 11)
    ]
    for line in table:
        print(" ".join(line))

if __name__ == "__main__":
    main()
