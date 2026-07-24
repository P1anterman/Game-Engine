from engine.mesh import Mesh

vertices = [
    (-1, -1, 0),
    ( 1, -1, 0),
    ( 1,  1, 0),
    (-1,  1, 0),
]

faces = [
    (0,1,2,3)
]

colors = [
    (180,180,180)
]

texCoords = [
    (0,0),
    (1,0),
    (1,1),
    (0,1)
]

PlaneMesh = Mesh(
    vertices,
    faces,
    colors,
    texCoords
)