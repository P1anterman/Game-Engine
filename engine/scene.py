class Scene:
    def __init__(self, screen, camera):
        self.objects = []
        self.screen = screen
        self.camera = camera
        
    def add(self, obj):
        self.objects.append(obj)

    def remove(self, obj):
        self.objects.remove(obj)