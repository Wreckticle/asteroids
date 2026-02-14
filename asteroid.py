import pygame
from circleshape import CircleShape
from constants import *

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
