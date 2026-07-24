from engine.mesh import Mesh
import math

vertices = []
faces = []

rings = 32
segments = 32

for ring in range(rings + 1):

    theta = math.pi * ring / rings

    for segment in range(segments):

        phi = 2 * math.pi * segment / segments

        x = math.sin(theta) * math.cos(phi)
        y = math.cos(theta)
        z = math.sin(theta) * math.sin(phi)

        vertices.append((x,y,z))
        
    for ring in range(rings):
        for segment in range(segments):

            current = ring * segments + segment

            nextSegment = ring * segments + (segment+1)%segments

            above = (ring+1)*segments + segment

            aboveNext = (ring+1)*segments + (segment+1)%segments

            faces.append(
            (
            current,
            nextSegment,
            aboveNext
            )
            )

            faces.append(
            (
            current,
            aboveNext,
            above
            )
            )

colors = [(150,150,255)] * len(faces)

texCoords = [
    1, 1,
    0, 1,
    1, 0,
    0, 0,
]

SphereMesh = Mesh(
    vertices,
    faces,
    colors,
    texCoords
)