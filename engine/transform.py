class Transform:

    def __init__(self, position, scale, rotation):
        self.position = position
        self.scale = scale
        self.rotation = rotation

    def move(self, difference):
        self.position = [self.position[0]+difference[0],self.position[1]+difference[1],self.position[2]+difference[2]]

    def rotate(self, difference):
        self.rotation = [self.rotation[0]+difference[0],self.rotation[1]+difference[1],self.rotation[2]+difference[2]]

    def size(self, difference):
        self.scale = [self.scale[0]+difference[0],self.scale[1]+difference[1],self.scale[2]+difference[2]]