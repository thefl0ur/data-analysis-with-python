#!/usr/bin/env python3

import re

def red_green_blue(filename="src/rgb.txt"):
    res = []
    with open(filename, 'r') as f:
        finds = re.findall(r'(\d+)\s+(\d+)\s+(\d+)\s*([\sa-zA-z]*)', f.read())
        for find in finds:
            res.append(f"{find[0]}\t{find[1]}\t{find[2]}\t{find[3].strip()}")
    return res


def main():
    pass

if __name__ == "__main__":
    main()
