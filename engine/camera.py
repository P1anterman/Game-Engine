import pygame
import math

class Camera:

    def __init__(self):
        self.position = [0, 0, 0]
        self.pitch = 0
        self.yaw = 0

        
        self.focal = (1280 / 2) / math.tan(math.radians(90) / 2)

        self.speed = 0.1
        self.sensitivity = 0.005
        self.settings = {
            "wireframe": False
        }

    def update(self):

        keys = pygame.key.get_pressed()

        forwardX = math.sin(self.yaw)
        forwardZ = math.cos(self.yaw)

        rightX = math.cos(self.yaw)
        rightZ = -math.sin(self.yaw)

        if keys[pygame.K_w]:
            self.position[0] += forwardX * self.speed
            self.position[2] += forwardZ * self.speed
        elif keys[pygame.K_s]:
            self.position[0] -= forwardX * self.speed
            self.position[2] -= forwardZ * self.speed

        if keys[pygame.K_d]:
            self.position[0] += rightX * self.speed
            self.position[2] += rightZ * self.speed
        elif keys[pygame.K_a]:
            self.position[0] -= rightX * self.speed
            self.position[2] -= rightZ * self.speed

    def mouseLook(self, dx, dy):
        self.yaw += dx * self.sensitivity
        
        self.pitch -= dy * self.sensitivity
        self.pitch = max(-math.radians(90), min(math.radians(90), self.pitch))
    
    def changeSettings(self,settings, value):
        self.settings[settings] = value