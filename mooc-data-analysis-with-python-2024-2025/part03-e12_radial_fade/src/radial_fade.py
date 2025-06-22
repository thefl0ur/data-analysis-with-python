#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

def center(img):
    return (img.shape[0] - 1)/2, (img.shape[1] - 1)/2

def radial_distance(img):
    x_center, y_center = center(img)
    xs,ys = np.indices(img.shape[:2])
    return np.sqrt((xs-x_center)**2 + (ys-y_center)**2)

def scale(img, tmin=0.0, tmax=1.0):
    """Returns a copy of array 'a' with its values scaled to be in the range [tmin,tmax]."""
    a_max = img.max()
    a_min = img.min()
    if a_min == a_max:
        cp = img.copy()
        cp[:] = tmin
        return cp
    return tmin + ((img-a_min)*(tmax-tmin))/(a_max-a_min)

def radial_mask(img):
    # need invert, so senter values be bigger
    return 1 - scale(radial_distance(img))

def radial_fade(img):
    mask = radial_mask(img)[:,:, np.newaxis]
    return img*mask

def main():
    path = "src/painting.png"
    img = plt.imread(path)
    _, axis = plt.subplots(3)
    axis[0].imshow(img)
    axis[1].imshow(radial_mask(img))
    axis[2].imshow(radial_fade(img))
    plt.show()

if __name__ == "__main__":
    main()
