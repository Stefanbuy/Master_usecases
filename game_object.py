class GameObject():
    def __init__(self,x,y):
        self.x = x
        self.y = y
        pass
    def draw(self,screen):
        raise NotImplementedError
    def update(self):
        pass

    def get_rect(self):
        pass
 