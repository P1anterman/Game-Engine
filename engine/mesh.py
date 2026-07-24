import numpy as np
class Mesh:

    def __init__(self, vertices, faces, colors, texCoords):

        self.vertices = np.array(
            vertices,
            dtype=np.float32
        )

        self.faces = faces

        self.colors = colors

        self.face_uv = texCoords