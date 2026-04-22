import pygame
from game_object import GameObject
class Padle(GameObject):
    def __init__(self, x, y,w,h):
        super().__init__(x, y)
        self.width = w
        self.height = h
    def draw(self, screen):
        pygame.draw.rect(screen,(255,255,255),(self.x-(self.width/2),self.y-(self.height/2),self.width,self.height)) #x,y,w,h
    def update(self,x,y):
        self.x = x
        self.y = y
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)