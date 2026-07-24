import pygame
import math

class Camera:

    def __init__(self):
        self.position = [0, 0, 0]
        self.pitch = 0
        self.yaw = 0
        
        self.focal = (1280 / 2) / math.tan(math.radians(90) / 2)

        self.speed = 9
        self.sensitivity = 0.005
        self.settings = {
            "wireframe": False,
            "mouse_locked": False
        }

    def update(self, dt):

        
        pygame.event.set_grab(self.settings["mouse_locked"])
        pygame.mouse.set_visible(not self.settings["mouse_locked"])

        keys = pygame.key.get_pressed()
            
        forwardX = math.sin(self.yaw)
        forwardZ = math.cos(self.yaw)

        rightX = math.cos(self.yaw)
        rightZ = -math.sin(self.yaw)

        if keys[pygame.K_w]:
            self.position[0] += forwardX * self.speed * dt
            self.position[2] += forwardZ * self.speed * dt
        elif keys[pygame.K_s]:
            self.position[0] -= forwardX * self.speed * dt
            self.position[2] -= forwardZ * self.speed * dt

        if keys[pygame.K_d]:
            self.position[0] += rightX * self.speed * dt
            self.position[2] += rightZ * self.speed * dt
        elif keys[pygame.K_a]:
            self.position[0] -= rightX * self.speed * dt
            self.position[2] -= rightZ * self.speed * dt

    def mouseLook(self, dx, dy):
        if self.settings["mouse_locked"]:
            self.yaw += dx * self.sensitivity
            
            self.pitch -= dy * self.sensitivity
            self.pitch = max(-math.radians(90), min(math.radians(90), self.pitch))
    
    def changeSettings(self,settings, value):
        self.settings[settings] = value