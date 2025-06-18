#!/usr/bin/env python3

def reverse_dictionary(d):
    out = {}
    for k, v in d.items():
        for w in v:
            if w not in out:
                out[w] = []

            out[w].append(k)
    return out
def main():
    pass

if __name__ == "__main__":
    main()
