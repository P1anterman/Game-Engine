from engine.mesh import Mesh

vertices = [
    (0, 1, 0),
    (-1, -1, 0),
    (1, -1, 0)
]

faces = [
    (0, 1, 2)
]

colors = [
    (255, 0, 0)
]

texCoords = [
    (0.5,0),
    (0,1),
    (1,1)
]

TriangleMesh = Mesh(
    vertices,
    faces,
    colors,
    texCoords
)