#!/usr/bin/env python3

import math

SHAPE_TRIANGLE = "triangle"
SHAPE_RECTANGLE = "rectangle"
SHAPE_CIRCLE = "circle"

def main():
    while True:
        shape = input("Choose a shape (triangle, rectangle, circle): ")
        if not shape:
            break
        if shape == SHAPE_TRIANGLE:
            base = input("Give base of the triangle: ")
            height =input("Give height of the triangle: ")
            area = 1/2 * float(base)* float(height)
        elif shape == SHAPE_RECTANGLE:
            width = input("Give width of the rectangle: ")
            height =input("Give height of the rectangle: ")
            area = float(width) * float(height)
        elif shape == SHAPE_CIRCLE:
             radius = input("Give radius of the circle: ")
             area = math.pi * math.pow(float(radius), 2)
        else:
            print("Unknown shape!")
            continue
        print(f"The area is {area:.6f}")

if __name__ == "__main__":
    main()

