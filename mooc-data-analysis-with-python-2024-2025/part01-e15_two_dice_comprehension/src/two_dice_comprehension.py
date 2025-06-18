#!/usr/bin/env python3

def main():
    [
        print((dice1, dice2)) for dice1 in range(1, 7) for dice2 in range(1, 7) if dice2+dice1 == 5
    ]

if __name__ == "__main__":
    main()
