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
        worldPoints = []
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
            


            if pointZ <= 0:
                pointList.append(None)
                worldPoints.append(None)
                continue

            screen_x = WIDTH/2 + (pointX / pointZ) * focal
            screen_y = HEIGHT/2 - (pointY / pointZ) * focal


            pointList.append((screen_x,screen_y))
            worldPoints.append((pointX,pointY,pointZ))
        
        visibleFaces = []
        for index,face in enumerate(faces):
            if any(worldPoints[i] is None for i in face):
                continue
            A = np.array(worldPoints[face[0]])
            B = np.array(worldPoints[face[1]])
            C = np.array(worldPoints[face[2]])
            D = np.array(worldPoints[face[3]])

            edge1 = B - A
            edge2 = C - A

            depth = (
                A[2] +
                B[2] +
                C[2] +
                D[2]
            ) / 4

            normal = np.cross(edge1,edge2)

            cameraVector = np.array([0,0,0])-A
            dot = np.dot(normal, cameraVector)

            if dot>0:
                
                visibleFaces.append((depth, index, face))
        visibleFaces.sort(reverse=True)
        for depth, index, face in visibleFaces:
            pygame.draw.polygon(screen,faceColor[index],[pointList[face[0]],pointList[face[1]],pointList[face[2]]],0)
            pygame.draw.polygon(screen,faceColor[index],[pointList[face[0]],pointList[face[2]],pointList[face[3]]],0)
        
newCube = Cube(5, [0,0,20],[0,0,0])
floor = Cube(20,[0,40,0],[0,0,0])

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

    keys = pygame.key.get_pressed()
    speed = 0.1
    forwardX = math.sin(yaw) * math.cos(pitch)
    forwardY = math.sin(pitch)
    forwardZ = math.cos(yaw) * math.cos(pitch)

    rightX = math.cos(yaw)
    rightZ = -math.sin(yaw)

    if keys[pygame.K_w]:
        camera_x += forwardX * speed
        camera_z += forwardZ * speed
    elif keys[pygame.K_s]:
        camera_x -= forwardX * speed
        camera_z -= forwardZ * speed

    if keys[pygame.K_d]:
        camera_x += rightX * speed
        camera_z += rightZ * speed
    elif keys[pygame.K_a]:
        camera_x -= rightX * speed
        camera_z -= rightZ * speed
        
                
    pygame.event.set_grab(True)

    newCube.rotate([math.radians(1),math.radians(0.1),0])

    pygame.display.flip()
    clock.tick(120)