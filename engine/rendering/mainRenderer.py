import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

import numpy as np

from .pointCalculation import *
from .shader import *

WIDTH = 1280
HEIGHT = 720


def edge(A, B, P):
    return (B[0]-A[0])*(P[1]-A[1])-(B[1]-A[1])*(P[0]-A[0])

def Rasterization(Scene,A,B,C,color):
    Ax, Ay = A
    Bx, By = B
    Cx, Cy = C

    min_x = min(Ax,Cx,Cy)
    max_x = max(Ax,Bx,Cx)

    min_y = min(Ay,By,Cy)
    max_y = max(Ay,By,Cy)

    min_x = max(0, int(min_x))
    max_x = min(WIDTH-1, int(max_x))

    min_y = max(0, int(min_y))
    max_y = min(HEIGHT-1, int(max_y))

    for y in range(min_y, max_y+1):
        for x in range(min_x, max_x+1):

            e0 = edge(A, B, (x,y))
            e1 = edge(B, C, (x,y))
            e2 = edge(C, A, (x,y))

            if (e0 >= 0 and e1 >= 0 and e2 >= 0) or (e0 <= 0 and e1 <= 0 and e2 <= 0):
                Scene.px[x,y] = color

class Renderer:

    vao = None
    vbo = None

    def renderInitialize():
        global vao
        global vbo

        initialize_shader()

        vao = glGenVertexArrays(1)

        vbo = glGenBuffers(1)

    def render(scene):

        glClearColor(
            0.4,
            0.7,
            1.0,
            1.0
        )
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        points = calculate(scene)

        

        glBindVertexArray(vao)

        glBindBuffer(GL_ARRAY_BUFFER, vbo)
        
        glBufferData(
            GL_ARRAY_BUFFER,
            points.nbytes,
            points,
            GL_STATIC_DRAW
        )

        stride = 9 * 4

        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(0))

        glEnableVertexAttribArray(1)
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(12))

        glEnableVertexAttribArray(2)
        glVertexAttribPointer(2, 2, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(24))

        glEnableVertexAttribArray(3)
        glVertexAttribPointer(3, 1, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(32))

        renderShader(scene, points)
        glDrawArrays(
            GL_TRIANGLES,
            0,
            len(points)//9
        )
        

