#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

def to_grayscale(image):
    return image @ np.array([0.2126, 0.7152, 0.0722])

def to_red(image):
    img = image
    img[:,:,(1,2)] = 0
    return img

def to_green(image):
    img = image
    img[:,:,(0,2)] = 0
    return img

def to_blue(image):
    img = image
    img[:,:,(0,1)] = 0
    return img

def main():
    path = "src/painting.png"

    plt.gray()
    plt.imshow(to_grayscale(plt.imread(path)))
    _, xs = plt.subplots(3)

    xs[0].imshow(to_red(plt.imread(path)))
    xs[1].imshow(to_green(plt.imread(path)))
    xs[2].imshow(to_blue(plt.imread(path)))
    plt.show()

if __name__ == "__main__":
    main()
