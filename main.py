import pygame
import math
import numpy as np

from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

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
screen = pygame.display.set_mode(
    (1280,720),
    DOUBLEBUF | OPENGL
)



pxArray = pygame.PixelArray(screen)
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)

class Scene:
    def __init__(self):
        self.objects = []
        self.screen = screen
        self.camera = camera
        self.px = pxArray
    
    def add(self, obj):
        self.objects.append(obj)

    def remove(self, obj):
        self.objects.remove(obj)

cube = Cube([5,5,5],[0,1,20],[math.radians(45),math.radians(45),0])
scene = Scene()

scene.add(cube)

current_state = "GAME"
wireframe = False

def draw_game():
    glClearColor(
        0.4,
        0.7,
        1.0,
        1.0
    )

    glClear(GL_COLOR_BUFFER_BIT)
    Renderer.render(scene)

while True:
    pygame.mouse.set_pos = (400, 300)

    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
            
            if event.key == pygame.K_1:
                if wireframe:
                    wireframe = False
                else:
                    wireframe = True
                camera.changeSettings("wireframe",wireframe)
            
        elif event.type == pygame.MOUSEMOTION:
            dx,dy = pygame.mouse.get_rel()
            camera.mouseLook(dx, dy)

    if current_state == "GAME":
        draw_game()
        

    camera.update()
    pygame.event.set_grab(True)
    pygame.display.flip()
    clock.tick(120)