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

def lerp_point(previous, current, t):
    return tuple(
        p + t * (c - p)
        for p, c in zip(previous, current)
    )

def clip_polygon(points):
    output = []

    for i in range(len(points)):
        current = points[i]
        previous = points[i-1]

        current_inside = current[2] >= NEAR
        previous_inside = previous[2] >= NEAR

        if current_inside and not previous_inside:
            t = (NEAR - previous[2]) / (current[2] - previous[2])
            intersection = lerp_point(previous, current, t)
            output.append(intersection)
            output.append(current)

        elif not current_inside and previous_inside:
            t = (NEAR - previous[2]) / (current[2] - previous[2])
            intersection = lerp_point(previous, current, t)
            output.append(intersection)

        elif current_inside and previous_inside:
            output.append(current)

    return output

def perspective(fov, aspect, near, far):

    f = 1 / math.tan(math.radians(fov) / 2)

    return np.array([
        [f/aspect, 0, 0, 0],
        [0, f, 0, 0],
        [0, 0, (far+near)/(near-far), (2*far*near)/(near-far)],
        [0, 0, -1, 0]
    ], dtype=np.float32)