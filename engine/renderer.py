import pygame
import numpy as np

WIDTH = 1280
HEIGHT = 720

import Functions as func

class Renderer:

    def render(scene):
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

                if pointZ <= 0.1:
                    pointList.append(None)
                else:
                    screen_x = WIDTH/2 + (pointX / pointZ) * scene.camera.focal
                    screen_y = HEIGHT/2 - (pointY / pointZ) * scene.camera.focal
                    pointList.append((screen_x, screen_y))

                worldPoints.append((pointX,pointY,pointZ))
            
            visibleFaces = []
            for index,face in enumerate(obj.faces):
                if any(worldPoints[i] is None for i in face): continue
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

                normal = np.cross(edge1, edge2)
                normal /= np.linalg.norm(normal)

                cameraVector = -A
                cameraVector /= np.linalg.norm(cameraVector)

                dot = np.dot(normal, cameraVector)

                if dot > 0 and any(worldPoints[i] is not None for i in face):
                    visibleFaces.append((depth, index, face))
            visibleFaces.sort(reverse=True)
            for depth, index, face in visibleFaces:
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

                for x,y,z in polygon:

                    sx = WIDTH/2 + x/z*scene.camera.focal
                    sy = HEIGHT/2 - y/z*scene.camera.focal

                    screen_points.append((sx,sy))


                pygame.draw.polygon(scene.screen,obj.faceColor[index],screen_points,scene.camera.settings["wireframe"])