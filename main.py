import pygame
import math
import numpy as np

from objects.cube import Cube
from engine.camera import Camera
from engine.renderer import Renderer
import Functions as func

fov = math.radians(90)
focal = (1280 / 2) / math.tan(fov / 2)


sensitivity = 0.01

WIDTH = 1280
HEIGHT = 720

camera = Camera()

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)


class Scene:
    def __init__(self):
        self.objects = []
        self.screen = screen
        self.camera = camera
    
    def add(self, obj):
        self.objects.append(obj)

    def remove(self, obj):
        self.objects.remove(obj)

cube = Cube([2,1,1],[10,0,0],[0,0,0])
scene = Scene()

scene.add(cube)

while True:
    pygame.mouse.set_pos = (400, 300)
    screen.fill((102, 178, 255))

    Renderer.render(scene)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()

            
        elif event.type == pygame.MOUSEMOTION:
            dx,dy = pygame.mouse.get_rel()
            camera.mouseLook(dx, dy)

    camera.update()
    pygame.event.set_grab(True)
    pygame.display.flip()
    clock.tick(120)