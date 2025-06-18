#!/usr/bin/env python3

class Prepend(object):
    def __init__(self, value):
        self.value = value

    def write(self, line):
        print(f"{self.value}{line}")
        
def main():
    pass

if __name__ == "__main__":
    main()
