from .transform import Transform

class Object3D:

    def __init__(self, mesh):

        self.mesh = mesh

        self.transform = Transform([0,0,0],[0,0,0],[0,0,0])