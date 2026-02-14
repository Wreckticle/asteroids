import pygame, random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        self.__x = x 
        self.__y = y 
        self.radius = radius
        super().__init__(self.__x,self.__y,self.radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            vector_a = self.velocity.rotate(random_angle)
            vector_b = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            a = Asteroid(self.position.x,self.position.y,new_radius)
            a.velocity = vector_a * 1.2
            b = Asteroid(self.position.x,self.position.y,new_radius)
            b.velocity = vector_b * 1.2


