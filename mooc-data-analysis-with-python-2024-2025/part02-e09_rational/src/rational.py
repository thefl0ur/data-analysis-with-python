#!/usr/bin/env python3
import math

class Rational(object):
    def __init__(self, numerator, divider):
        self.numerator = numerator
        self.divider = divider
    

    def __add__(self, other): # +
        common = self.divider * other.divider
        numerator = self.numerator * int(common / self.divider) + other.numerator * int(common / other.divider)
        divider = common

        return Rational(numerator, divider)

    def __sub__(self, other): # -
        common = self.divider * other.divider

        numerator = self.numerator * int(common / self.divider) - other.numerator * int(common / other.divider)
        divider = common

        return Rational(numerator, divider)
    
    def __mul__(self, other): # *
        numerator = self.numerator * other.numerator
        divider = self.divider * other.divider

        return Rational(numerator, divider)

    def __truediv__(self, other): # /
        numerator = self.numerator * other.divider
        divider = self.divider * other.numerator

        return Rational(numerator, divider)

    def __gt__(self, other): # >
        common =  self.divider * other.divider

        return (self.numerator * common) > (other.numerator * common)

    def __lt__(self, other): # <
        common =  self.divider * other.divider

        return (self.numerator * common) < (other.numerator * common)

    def __eq__(self, other): # ==
        common =  self.divider * other.divider

        return (self.numerator * common) == (other.numerator * common)

    def __str__(self):
        return f"{self.numerator}/{self.divider}"

def main():
    r1=Rational(1,4)
    r2=Rational(2,3)
    print(r1)
    print(r2)
    print(r1*r2)
    print(r1/r2)
    print(r1+r2)
    print(r1-r2)
    print(Rational(1,2) == Rational(2,4))
    print(Rational(1,2) > Rational(2,4))
    print(Rational(1,2) < Rational(2,4))

if __name__ == "__main__":
    main()
