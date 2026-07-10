import pygame
import math
import numpy as np

Objects = []

fov = math.radians(90)
focal = (1280 / 2) / math.tan(fov / 2)

pitch,yaw = 0,0
camera_x,camera_y,camera_z = 0,0,0

sensitivity = 0.01

WIDTH = 1280
HEIGHT = 720

positionMatrix = [
    (1,1,1),(1,1,-1),
    (-1,1,1),(-1,1,-1),
    (1,-1,1),(1,-1,-1),
    (-1,-1,1),(-1,-1,-1)
]

faces = [
    (0,1,3,2),   # front
    (4,5,7,6),   # back
    (0,1,5,4),   # top
    (2,3,7,6),   # bottom
    (0,2,6,4),   # left
    (1,3,7,5)    # right
]

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)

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

#Cube Class with position multiplied by size to create verticies
class Cube:

    def __init__(self, size, position,rotation):
        self.size = size
        self.position = position
        self.rotation = rotation
        Objects.append(self)
    
    def move(self, difference):
        self.position = [self.position[0]+difference[0],self.position[1]+difference[1],self.position[2]+difference[2]]

    def rotate(self, difference):
        self.rotation = [self.rotation[0]+difference[0],self.rotation[1]+difference[1],self.rotation[2]+difference[2]]
    
    def draw(self):
        pointList = []
        for p in positionMatrix:

            pointX = self.size * p[0]
            pointY = self.size * p[1]
            pointZ = self.size * p[2]

            pointX, pointY, pointZ = rotate(
                pointX,
                pointY,
                pointZ,
                self.rotation[0],
                self.rotation[1],
                self.rotation[2]
            )

            pointX += self.position[0]
            pointY += self.position[1]
            pointZ += self.position[2]

            # move world relative to camera
            pointX -= camera_x
            pointY -= camera_y
            pointZ -= camera_z


            # rotate opposite direction of camera
            pointX, pointY, pointZ = rotate(
                pointX,
                pointY,
                pointZ,
                -pitch,
                -yaw,
                0
            )
            

            screen_x = WIDTH/2 + (pointX / pointZ) * focal
            screen_y = HEIGHT/2 - (pointY / pointZ) * focal

            if pointZ <= 0:
                pointList.append(None)
                continue

            pygame.draw.circle(screen,(0,0,0),(screen_x,screen_y),2)


            pointList.append((screen_x,screen_y))
        edges = [
            (0,1),(0,2),(0,4),
            (3,1),(3,2),(3,7),
            (5,1),(5,4),(5,7),
            (6,2),(6,4),(6,7)
        ]
        for a,b in edges:
            if pointList[a] is None or pointList[b] is None:
                continue
            pygame.draw.line(screen,(0,0,0),pointList[a],pointList[b])
                

newCube = Cube(5, [0,0,20],[0,0,0])

moving = 1

while True:
    pygame.mouse.set_pos = (400, 300)
    screen.fill((102, 178, 255))

    for object in Objects:
        object.draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
        elif event.type == pygame.MOUSEMOTION:
            dx,dy = pygame.mouse.get_rel()
            yaw += dx * sensitivity
            pitch -= dy * sensitivity
                
    pygame.event.set_grab(True)

    newCube.rotate([math.radians(1),math.radians(1),math.radians(1)])
        
    pygame.display.flip()
    clock.tick(120)