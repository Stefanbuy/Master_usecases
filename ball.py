from game_object import GameObject
import pygame
import math
import numpy as np
import random

#class Vec2:
#    def __init__(self, x, y):
#        self.x = x
#        self.y = y

#    def normalize(self):
#        length = math.sqrt(self.x * self.x + self.y * self.y)
#        if length == 0:
#            return Vec2(0, 0)
#        return Vec2(self.x / length, self.y / length)

class Ball(GameObject):
    def __init__(self,x,y,radius,initial_x_dir,initial_y_dir,screen_width,screen_height):
        super().__init__(x,y)
        self.radius = radius
        #self.x_speed
        #self.y_speed = self.normalize
        self.screen_widht = screen_width
        self.screen_height = screen_height
        
        self.base_speed =80
        self.current_speed = self.base_speed
        self.direction = None #= pygame.math.Vector2(initial_x_dir, initial_y_dir).normalize()
        self.position = None #= pygame.math.Vector2(self.screen_widht/2, self.screen_height/2)
        self.velocity = None #= self.direction * self.current_speed    
        pygame.mixer.init(frequency=44100, size=-16, channels=1)
        self.base_frquency = 440
        self.spawn_ball(random.choice([1, -1]))

    #Based on GPT code
    def create_tone(self,frequency=440, duration=0.1, volume=0.5):
        sample_rate = 44100
        time = np.linspace(0, duration, int(sample_rate * duration), False)

        wave = np.sin(2 * np.pi * frequency * time)

        audio = (wave * 32767 * volume).astype(np.int16)
        audio = np.column_stack((audio, audio))
        return pygame.sndarray.make_sound(audio)

    def draw(self,screen):
        pygame.draw.circle(screen,radius=self.radius,center=(self.position.x,self.position.y),color=(255,255,255))
    
    def spawn_ball(self,dir):
        #Random direction
        x_speed = np.random.uniform(-0.5, 0.5)
        print(dir)
        self.direction = pygame.math.Vector2(x_speed, dir).normalize()
        
        #reset position
        self.position = pygame.math.Vector2(self.screen_widht/2, self.screen_height/2)

        #reset speed.
        self.current_speed = self.base_speed


        pass

    def score(self,point_to):
        self.spawn_ball(random.choice([1, -1]))


    def update(self,delta):
        #self.x +=self.x_speed *delta
        #self.y += self.y_speed * delta

        self.velocity = self.direction * self.current_speed
        self.position += self.velocity * delta


        #wall collisions
        if self.position.x <= 0:
            self.position.x = 0
            self.collision_x()
        elif self.position.x + self.radius >= self.screen_widht:
            self.position.x = self.screen_widht - self.radius
            self.collision_x()

       

    def collision_sound(self):

        frequency = self.base_frquency * (self.current_speed/self.base_speed)
        bounce_sound = self.create_tone(frequency)
        bounce_sound.play()

    def speed_up(self):
        self.current_speed += 10
    def collision_x(self):
        #self.x_speed *= -1
        self.direction.x *=-1
        self.speed_up()
        self.collision_sound()

    def paddle_collision(self):
        if self.velocity.y > 0:
            self.position.y -= self.radius
            pass
        else:
            self.position.y += self.radius
            pass

        #self.y_speed *= -1
        self.direction.y *=-1
        self.speed_up()
        self.collision_sound()

    def get_rect(self):
        return pygame.Rect(self.position.x, self.position.y, self.radius*2, self.radius*2)