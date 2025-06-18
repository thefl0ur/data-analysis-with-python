#!/usr/bin/env python3

def triple(value):
    return value*3

def square(value):
    return value*value

def main():
    for value in range(1, 11):
        tripple_value = triple(value)
        square_value = square(value)
        if square_value > tripple_value:
            break
        print(f"triple({value})=={tripple_value} square({value})=={square_value}")

if __name__ == "__main__":
    main()
