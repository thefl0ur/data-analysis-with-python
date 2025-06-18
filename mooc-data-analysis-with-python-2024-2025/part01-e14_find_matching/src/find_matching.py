#!/usr/bin/env python3

def find_matching(L, pattern):
    return [
        i for i, value in enumerate(L) if pattern in value
    ]

def main():
    pass

if __name__ == "__main__":
    main()
