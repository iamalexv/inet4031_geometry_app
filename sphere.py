# inspiration code for Python Unit Testing Project

import math

def surfaceArea(r):
    return 4 * math.pi * (r ** 2)

def volume(r):
    return (4/3) * math.pi * (r ** 3)

def prompt():
    print()
    print("------------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("------------------------------------------------------------")
    radius = int(input("Please Enter the radius :"))
    print("Volume:", volume(radius))

if __name__ == '__main__':
    prompt()

