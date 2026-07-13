import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

import numpy as np

WIDTH = 1280
HEIGHT = 720

import Functions as func

vertex_shader = """
#version 330

layout(location = 0) in vec2 position;

void main()
{
    gl_Position = vec4(position.x, position.y, 0.0, 1.0);
}
"""


fragment_shader = """
#version 330

out vec4 color;

void main()
{
    color = vec4(1.0,0.0,0.0,1.0);
}
"""

def create_shader():
    
    vertex = glCreateShader(GL_VERTEX_SHADER)
    glShaderSource(vertex, vertex_shader)
    glCompileShader(vertex)


    fragment = glCreateShader(GL_FRAGMENT_SHADER)
    glShaderSource(fragment, fragment_shader)
    glCompileShader(fragment)


    program = glCreateProgram()

    glAttachShader(program, vertex)
    glAttachShader(program, fragment)

    glLinkProgram(program)


    return program  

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

    def render(scene):

        renderQueue = []

        points = []

        for obj in scene.objects:
            pointList = []
            worldPoints = []

            for p in obj.posMatrix:

                pointX = obj.size[0] * p[0]
                pointY = obj.size[1] * p[1]
                pointZ = obj.size[2] * p[2]

                pointX, pointY, pointZ = func.rotate(
                    pointX,
                    pointY,
                    pointZ,
                    obj.rotation[0],
                    obj.rotation[1],
                    obj.rotation[2]
                )

                pointX += obj.position[0]
                pointY += obj.position[1]
                pointZ += obj.position[2]

                # move world relative to camera
                pointX -= scene.camera.position[0]
                pointY -= scene.camera.position[1]
                pointZ -= scene.camera.position[2]


                # rotate opposite direction of camera
                pointX, pointY, pointZ = func.rotate(
                    pointX,
                    pointY,
                    pointZ,
                    -scene.camera.pitch,
                    -scene.camera.yaw,
                    0
                )

                worldPoints.append((pointX,pointY,pointZ))

                if pointZ <= 0.1:
                    pointList.append(None)
                else:

                    screen_x = WIDTH/2 + (pointX / pointZ) * scene.camera.focal
                    screen_y = HEIGHT/2 - (pointY / pointZ) * scene.camera.focal

                    pointList.append((screen_x, screen_y))
            
            for index,face in enumerate(obj.faces):

                if any(worldPoints[i] is None for i in face): 
                    continue

                A = np.array(worldPoints[face[0]])
                B = np.array(worldPoints[face[1]])
                C = np.array(worldPoints[face[2]])
                D = np.array(worldPoints[face[3]])

                edge1 = B - A
                edge2 = C - A

                normal = np.cross(edge1, edge2)

                cameraVector = -A

                if np.dot(normal,cameraVector) <= 0:
                    continue

                depth = (
                    A[2] +
                    B[2] +
                    C[2] +
                    D[2]
                ) / 4

                polygon = [
                    worldPoints[face[0]],
                    worldPoints[face[1]],
                    worldPoints[face[2]],
                    worldPoints[face[3]]
                ]

                polygon = func.clip_polygon(polygon)

                if len(polygon) < 3:
                    continue

                screen_points = []
                for x, y, z in polygon:

                    sx = WIDTH/2 + x/z * scene.camera.focal
                    sy = HEIGHT/2 - y/z * scene.camera.focal

                    screen_points.append((sx, sy))

                depth = sum(point[2] for point in polygon) / len(polygon)

                renderQueue.append(
                    (
                        depth,
                        obj.faceColor[index],
                        screen_points
                    )
                )

        renderQueue.sort(reverse=True)

        

        for depth, color, polygon in renderQueue:
            for i in range(1, len(polygon)-1):

                triangle = [
                    polygon[0],
                    polygon[i],
                    polygon[i+1]
                ]

                for x,y in triangle:

                    gl_x = (x / WIDTH) * 2 - 1
                    gl_y = 1 - (y / HEIGHT) * 2

                    points.append((gl_x, gl_y))
            
            print("----------")

        points = np.array(points, dtype=np.float32)

        vbo = glGenBuffers(1)

        vao = glGenVertexArrays(1)

        glBindVertexArray(vao)

        glBindBuffer(GL_ARRAY_BUFFER, vbo)
        
        glBufferData(
            GL_ARRAY_BUFFER,
            points.nbytes,
            points,
            GL_STATIC_DRAW
        )

        glVertexAttribPointer(
            0,
            2,
            GL_FLOAT,
            GL_FALSE,
            0,
            None
        )

        shader = create_shader()

        glEnableVertexAttribArray(0)

        glUseProgram(shader)
        glDrawArrays(
            GL_TRIANGLES,
            0,
            len(points)
        )

