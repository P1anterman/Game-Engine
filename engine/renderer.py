import pygame
import numpy as np

WIDTH = 1280
HEIGHT = 720

import Functions as func

class Renderer:

    def render(scene):

        renderQueue = []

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

        for depth, color, screen_points  in renderQueue:
            pygame.draw.polygon(
                scene.screen,
                color,
                screen_points,
                scene.camera.settings["wireframe"]
            )