import pygame
class Client():
    def __init__(self,id):
        self.id = id
        self.x = 0
        self.y = 0
        pass

class mocked_inputs():
    def __init__(self,  w, h):
        self.clients = []
        self.clients.append(Client("1"))
        
        self.w = w
        self.h = h
        pass
    
    def update(self):
        
        mouse_x, mouse_y = pygame.mouse.get_pos()

        norm_x = mouse_x / self.w
        norm_y = mouse_y / self.h

        client = self.clients[0]
        client.x = norm_x
        client.y = norm_y