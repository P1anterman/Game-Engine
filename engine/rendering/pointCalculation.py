import numpy as np
from .. import functions as func

WIDTH = 1280
HEIGHT = 720

def calculate(scene):
    renderQueue = []
    points = []
    
    for obj in scene.objects:
        pointList = []
        worldPoints = []

        for p in obj.mesh.vertices:

            pointX = obj.transform.scale[0] * p[0]
            pointY = obj.transform.scale[1] * p[1]
            pointZ = obj.transform.scale[2] * p[2]

            pointX, pointY, pointZ = func.rotate(
                pointX,
                pointY,
                pointZ,
                obj.transform.rotation[0],
                obj.transform.rotation[1],
                obj.transform.rotation[2]
            )

            pointX += obj.transform.position[0]
            pointY += obj.transform.position[1]
            pointZ += obj.transform.position[2]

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
        
        for index, face in enumerate(obj.mesh.faces):

            if any(worldPoints[i] is None for i in face):
                continue

            face_uvs = obj.mesh.face_uv

            polygon = [
                (*worldPoints[face[j]], *face_uvs[j])
                for j in range(len(face))
            ]

            polygon = func.clip_polygon(polygon)

            if len(polygon) < 3:
                continue

            depth = sum(point[2] for point in polygon) / len(polygon)

            screen_points = []
            for x, y, z, u, v in polygon:
                sx = WIDTH/2 + (x / z) * scene.camera.focal
                sy = HEIGHT/2 - (y / z) * scene.camera.focal
                screen_points.append((sx, sy, z, u, v))

            renderQueue.append(
                (
                    depth,
                    obj.mesh.colors[index],
                    screen_points,
                )
            )
            
    renderQueue.sort(reverse=True)

    for depth, color, polygon in renderQueue:

        r = color[0] / 255
        g = color[1] / 255
        b = color[2] / 255

        for i in range(1, len(polygon) - 1):

            triangle = [
                polygon[0],
                polygon[i],
                polygon[i + 1]
            ]

            for (x, y, z, u, v) in triangle:

                near = 0.1
                far = 1000.0

                w = z

                gl_x = (x / WIDTH) * 2 - 1
                gl_y = 1 - (y / HEIGHT) * 2
                gl_z = ((z - near) / (far - near)) * 2 - 1

                points.extend([
                    gl_x,
                    gl_y,
                    gl_z,
                    r,
                    g,
                    b,
                    u,
                    v,
                    w
                ])

    points = np.array(points, dtype=np.float32)

    return points