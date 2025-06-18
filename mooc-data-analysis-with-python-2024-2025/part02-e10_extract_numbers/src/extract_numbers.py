#!/usr/bin/env python3

def extract_numbers(s):
    res = []
    for word in s.split():
        for func in [int, float]:
            try:
                value = func(word)
            except:
                continue

            res.append(value)
            break
                
    return res

def main():
    print(extract_numbers("abd 123 1.2 test 13.2 -1"))

if __name__ == "__main__":
    main()
