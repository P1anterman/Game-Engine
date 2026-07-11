import pygame
import math
import numpy as np

def rotateX(x, y, z, angle):
    cos = math.cos(angle)
    sin = math.sin(angle)

    newX = x
    newY = y*cos - z*sin
    newZ = y*sin + z*cos

    return newX, newY, newZ

def rotateY(x, y, z, angle):
    cos = math.cos(angle)
    sin = math.sin(angle)

    newX = x*cos + z*sin
    newY = y
    newZ = -x*sin + z*cos

    return newX, newY, newZ

def rotateZ(x, y, z, angle):
    cos = math.cos(angle)
    sin = math.sin(angle)

    newX = x*cos - y*sin
    newY = x*sin + y*cos
    newZ = z

    return newX, newY, newZ

def rotate(x, y, z, rx, ry, rz):

    x, y, z = rotateY(x, y, z, ry)
    x, y, z = rotateX(x, y, z, -rx)

    return x, y, z