import pygame
from pygame.locals import *


import math
import numpy as np


from OpenGL.GL import *
from OpenGL.GLU import *


from engine.camera import Camera
from engine.scene import Scene
from engine.rendering.mainRenderer import Renderer

from engine.meshes import CubeMesh, PlaneMesh, TriangleMesh, SphereMesh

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



camera = Camera()
scene = Scene(screen, camera)

cube = Object3D(CubeMesh)
cube.transform.size([2,2,2])
cube.transform.move([0,0,5])

cube2 = Object3D(CubeMesh)
cube2.transform.size([1,3,1])
cube2.transform.move([0,0,5])

triangle = Object3D(TriangleMesh)
triangle.transform.size([2,3,2])
triangle.transform.move([0,0,-5])

scene.add(cube)
scene.add(cube2)
scene.add(triangle)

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
                camera.changeSettings("wireframe",not camera.settings["wireframe"])
            if event.key == pygame.K_z:
                camera.changeSettings("mouse_locked",not camera.settings["mouse_locked"])
        elif event.type == pygame.MOUSEMOTION:
            dx,dy = pygame.mouse.get_rel()
            camera.mouseLook(dx, dy)


    Renderer.render(scene)
        
    dt = clock.tick(120)/1000.0
    camera.update(dt)
    pygame.display.flip()

    cube.transform.rotate([math.radians(15*dt),math.radians(15*dt),0])
    cube2.transform.rotate([-math.radians(30*dt),-math.radians(30*dt),0])

    fps = clock.get_fps()
    pygame.display.set_caption(f"OpenGL Window | FPS: {fps:.2f}")