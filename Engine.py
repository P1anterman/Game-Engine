import pygame
import math

Objects = []

fov = math.radians(90)
focal = (1280 / 2) / math.tan(fov / 2)

WIDTH = 1280
HEIGHT = 720

positionMatrix = [
    (1,1,1),(1,1,-1),
    (-1,1,1),(-1,1,-1),
    (1,-1,1),(1,-1,-1),
    (-1,-1,1),(-1,-1,-1)
]

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)

#Cube Class with position multiplied by size to create verticies
class Cube:

    def __init__(self, size, position):
        self.size = size
        self.position = position
        Objects.append(self)
    
    def move(self, difference):
        self.position = [self.position[0]+difference[0],self.position[1]+difference[1],self.position[2]+difference[2]]
    
    def draw(self):
        pointList = []
        for p in positionMatrix:

            pointX = self.position[0]+self.size*p[0]
            pointY = self.position[1]+self.size*p[1]
            pointZ = self.position[2]+self.size*p[2]
            screen_x = WIDTH/2 + (pointX / pointZ) * focal
            screen_y = HEIGHT/2 + (pointY / pointZ) * focal

            pygame.draw.circle(screen,(0,0,0),(screen_x,screen_y),2)

            pointList.append((screen_x,screen_y))
        
        for p in pointList:
            for p2 in pointList:
                if p==p2:
                    continue
                pygame.draw.line(screen,(0,0,0),p,p2)

newCube = Cube(5, [0,0,20])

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
    
    pygame.event.set_grab(True)

    #Showcasing the moving of X,Y
    if moving == 1:
        newCube.move([-0.1,0,0])
        if newCube.position[0]<=-15:
            moving+=1
    elif moving == 2:
        newCube.move([0.1,0,0])
        if newCube.position[0]>=0:
            moving+=1
    elif moving == 3:
        newCube.move([0,-0.1,0])
        if newCube.position[1]<=-15:
            moving+=1
    elif moving == 4:
        newCube.move([0,0.1,0])
        if newCube.position[1]>=0:
            moving=1
        
    pygame.display.flip()
    clock.tick(120)