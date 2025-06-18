import math

__doc__ = "Module for calculating truangle hypotenuse and area"
__version__ = "0.0.1"
__author__ = "thefl0ur"

def hypotenuse(a, b):
    """
    Calculate hypotenuse by sqrt(a^2 + b^2)
    """
    return math.sqrt(math.pow(a, 2) + math.pow(b, 2))

def area(a, b):
    """
    Calculate area as (a*b)/2
    """
    return (a*b)/2

