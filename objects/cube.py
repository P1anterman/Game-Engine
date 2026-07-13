import pygame
import math
import numpy as np

positionMatrix = [
    (1,1,1),(1,1,-1),
    (-1,1,1),(-1,1,-1),
    (1,-1,1),(1,-1,-1),
    (-1,-1,1),(-1,-1,-1)
]



faces = [
    (0,1,3,2),   # front
    (6,7,5,4),   # back
    (4,5,1,0),   # top
    (2,3,7,6),   # bottom
    (0,2,6,4),   # left
    (5,7,3,1)    # right
]

faceColor = [
    (0,255,0),   # front
    (255,0,0),   # back
    (0,0,255),   # top
    (255,255,0), # bottom
    (0,255,255), # left
    (255,0,255)  # right
]

edges = [
    (0,1),(0,2),(0,4),
    (3,1),(3,2),(3,7),
    (5,1),(5,4),(5,7),
    (6,2),(6,4),(6,7)
]


#Cube Class with position multiplied by size to create verticies
class Cube:

    def __init__(self, size, position,rotation):
        self.size = size
        self.position = position
        self.rotation = rotation
        self.posMatrix = positionMatrix
        self.faces = faces
        self.faceColor = faceColor
        self.edges = edges
    
    def move(self, difference):
        self.position = [self.position[0]+difference[0],self.position[1]+difference[1],self.position[2]+difference[2]]

    def rotate(self, difference):
        self.rotation = [self.rotation[0]+difference[0],self.rotation[1]+difference[1],self.rotation[2]+difference[2]]