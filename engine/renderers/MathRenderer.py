import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

import numpy as np

WIDTH = 1280
HEIGHT = 720

import engine.functions as func

vertex_shader = """
#version 330

layout(location = 0) in vec3 position;
layout(location = 1) in vec3 vertexColor;

out vec3 fragColor;

void main()
{
    gl_Position = vec4(position, 1.0);
    fragColor = vertexColor;
}
"""


fragment_shader = """
#version 330

in vec3 fragColor;

out vec4 color;

void main()
{
    color = vec4(fragColor,1.0);
}
"""

def create_shader():

    vertex = glCreateShader(GL_VERTEX_SHADER)
    glShaderSource(vertex, vertex_shader)
    glCompileShader(vertex)

    if not glGetShaderiv(vertex, GL_COMPILE_STATUS):
        print(glGetShaderInfoLog(vertex).decode())
        raise RuntimeError("Vertex shader failed")

    fragment = glCreateShader(GL_FRAGMENT_SHADER)
    glShaderSource(fragment, fragment_shader)
    glCompileShader(fragment)

    if not glGetShaderiv(fragment, GL_COMPILE_STATUS):
        print(glGetShaderInfoLog(fragment).decode())
        raise RuntimeError("Fragment shader failed")

    program = glCreateProgram()

    glAttachShader(program, vertex)
    glAttachShader(program, fragment)

    glLinkProgram(program)

    if not glGetProgramiv(program, GL_LINK_STATUS):
        print(glGetProgramInfoLog(program).decode())
        raise RuntimeError("Shader link failed")

    glDeleteShader(vertex)
    glDeleteShader(fragment)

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

    shader = None
    vao = None
    vbo = None

    def renderInitialize():
        global shader
        global vao
        global vbo

        shader = create_shader()

        vao = glGenVertexArrays(1)

        vbo = glGenBuffers(1)

    def render(scene):

        glClearColor(
            0.4,
            0.7,
            1.0,
            1.0
        )

        glClear(GL_COLOR_BUFFER_BIT)

        renderQueue = []

        points = []

        for obj in scene.objects:
            pointList = []
            worldPoints = []

            for p in obj.mesh.vertices:

                pointX = obj.scale[0] * p[0]
                pointY = obj.scale[1] * p[1]
                pointZ = obj.scale[2] * p[2]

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
            
            for index,face in enumerate(obj.mesh.faces):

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
                depth = sum(point[2] for point in polygon) / len(polygon)
                for x, y, z in polygon:

                    sx = WIDTH/2 + x/z * scene.camera.focal
                    sy = HEIGHT/2 - y/z * scene.camera.focal

                    screen_points.append((sx, sy, depth))

                

                renderQueue.append(
                    (
                        depth,
                        obj.mesh.colors[index],
                        screen_points
                    )
                )

        renderQueue.sort(reverse=True)

        

        for depth, color, polygon in renderQueue:
            for i in range(1, len(polygon)-1):

                r = color[0] / 255
                g = color[1] / 255
                b = color[2] / 255

                triangle = [
                    polygon[0],
                    polygon[i],
                    polygon[i+1]
                ]
                
                for x,y,z in triangle:

                    near = 0.1
                    far = 1000.0

                    gl_x = (x / WIDTH) * 2 - 1
                    gl_y = 1 - (y / HEIGHT) * 2
                    gl_z = ((z - near) / (far - near)) * 2 - 1

                    points.extend([
                        gl_x,
                        gl_y,
                        gl_z,
                        r,
                        g,
                        b
                    ])

        points = np.array(points, dtype=np.float32)

        glBindVertexArray(vao)

        glBindBuffer(GL_ARRAY_BUFFER, vbo)
        
        glBufferData(
            GL_ARRAY_BUFFER,
            points.nbytes,
            points,
            GL_STATIC_DRAW
        )

        stride = 6 * 4
        glVertexAttribPointer(
            0,
            3,
            GL_FLOAT,
            GL_FALSE,
            stride,
            ctypes.c_void_p(0)
        )

        glEnableVertexAttribArray(0)

        glVertexAttribPointer(
            1,          # attribute 1
            3,          # r,g,b
            GL_FLOAT,
            GL_FALSE,
            stride,
            ctypes.c_void_p(12)    # skip x,y (2 floats = 8 bytes)
        )

        glEnableVertexAttribArray(1)

        glUseProgram(shader)
        glDrawArrays(
            GL_TRIANGLES,
            0,
            len(points)//6
        )

