#!/usr/bin/env python3

import re


def file_listing(filename="src/listing.txt"):
    res = []
    with open(filename, "r") as file:
        for line in file:
            foo = re.search(r'(\d{1,} \w{3}\s{1,2}.*)', line)
            if not foo:
                continue
            parts = foo.group().split()
            pp = parts[3].split(":")
            res.append(
                (
                    int(parts[0]),
                    parts[1],
                    int(parts[2]),
                    int(pp[0]),
                    int(pp[1]),
                    parts[4],
                )
            )
    return res
def main():
    pass

if __name__ == "__main__":
    main()
