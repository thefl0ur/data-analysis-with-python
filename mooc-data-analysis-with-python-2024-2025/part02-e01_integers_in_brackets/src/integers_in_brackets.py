#!/usr/bin/env python3

import re

def integers_in_brackets(s):
    return list(map(int, re.findall(r'\[(\s*[-+]?[0-9]+\s?)\]', s)))

def main():
    pass

if __name__ == "__main__":
    main()
