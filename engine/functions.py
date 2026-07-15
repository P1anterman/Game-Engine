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

NEAR = 0.1

def clip_polygon(points):

    output = []

    for i in range(len(points)):

        current = points[i]
        previous = points[i-1]

        current_inside = current[2] >= NEAR
        previous_inside = previous[2] >= NEAR

        # entering
        if current_inside and not previous_inside:

            t = (NEAR - previous[2]) / (current[2] - previous[2])

            intersection = (
                previous[0] + t*(current[0]-previous[0]),
                previous[1] + t*(current[1]-previous[1]),
                NEAR
            )

            output.append(intersection)
            output.append(current)

        # leaving
        elif not current_inside and previous_inside:

            t = (NEAR - previous[2]) / (current[2] - previous[2])

            intersection = (
                previous[0] + t*(current[0]-previous[0]),
                previous[1] + t*(current[1]-previous[1]),
                NEAR
            )

            output.append(intersection)

        # both inside
        elif current_inside and previous_inside:

            output.append(current)

    return output