#!/usr/bin/env python3

def sum_equation(L):
    if not L:
        return "0 = 0"

    tmp = " + ".join(map(str,L))
    return f"{tmp} = {sum(L)}"

def main():
    pass

if __name__ == "__main__":
    main()
