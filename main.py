import pygame
from pygame.locals import *


import math
import numpy as np


from OpenGL.GL import *
from OpenGL.GLU import *


from engine.camera import Camera
from engine.scene import Scene
from engine.renderers.MathRenderer import Renderer

from engine.meshes.cube import CubeMesh
from engine.object import Object3D

fov = math.radians(90)
focal = (1280 / 2) / math.tan(fov / 2)

sensitivity = 0.01

WIDTH = 1280
HEIGHT = 720

pygame.init()

screen = pygame.display.set_mode(
    (1280,720),
    DOUBLEBUF | OPENGL
)

clock = pygame.time.Clock()
pygame.mouse.set_visible(False)


camera = Camera()
scene = Scene(screen, camera)

cube = Object3D(CubeMesh)
cube.position = [0,0,5]
cube.scale = [2,2,2]


scene.add(cube)

current_state = "GAME"
wireframe = False

Renderer.renderInitialize()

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


    Renderer.render(scene)
        
    dt = clock.tick(120)/1000.0
    camera.update(dt)
    pygame.event.set_grab(True)
    pygame.display.flip()

    fps = clock.get_fps()
    pygame.display.set_caption(f"OpenGL Window | FPS: {fps:.2f}")