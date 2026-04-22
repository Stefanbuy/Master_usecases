from input_layer import Input_layer
import pygame
from padle import Padle
from typing import List
from ball import Ball

class game_layer():
    def __init__(self):
        pygame.init()
        self.padles : List[Padle] = []         

        #Score
        self.player_score = 0
        self.enemy_score = 0


        # Window setup
        self.screen = pygame.display.set_mode((800, 600))
        self.width = self.screen.get_width()
        self.height = self.screen.get_height()
        self.input_layer = Input_layer(self.padles,self.width,self.height)
        pygame.display.set_caption("Box Example")
        self.ball = Ball(self.width/2,self.height/2,10,10,50,self.width,self.height)

        self.clock = pygame.time.Clock()
        #TODO add delta.
        self.padles.append(Padle(self.width/2,self.height-100,40,10))
        self.padles.append(Padle(self.width/2,self.height-100,40,10))        
        

    def check_score(self):
        #Score Top bottom collision
        if self.ball.position.y <= 0:
            #self.ball.score("player")
            self.player_score += 1
            self.ball.spawn_ball(1)
            #TODO notify smartphone.
            pass
        elif self.ball.position.y +self.ball.radius >= self.height:
            #self.ball.score("ai")
            self.enemy_score +=1
            self.ball.spawn_ball(-1)
            pass


    def update(self,delta):
        self.input_layer.get_current_clients()

        self.ball.update(delta)
        
        for padle in self.padles:
            #Collision test
            if self.ball.get_rect().colliderect(padle.get_rect()):
                self.ball.paddle_collision()
        
        self.check_score()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    def draw(self):
        #black background
        self.screen.fill((0, 0, 0))

        self.ball.draw(self.screen)


        for padle in self.padles:
            # Draw a box (rectangle)
            padle.draw(self.screen)

        
        #pygame.draw.rect(self.screen, (255, 255, 255), (300, 200, 200, 150))

        # Update display
        pygame.display.flip()

    
    def main_loop(self):
        running = True
        while running:
            dt = self.clock.tick(60) / 1000
            self.update(dt)
            self.draw()
            


            # Limit FPS
            

        pygame.quit()
        
game = game_layer()
game.main_loop()





#TODO score
#TODO Switch player and Enemies position
#TODO Enemy ai
#TODO make padle not be on phone but above it.
#TODO making it phone playable.
#TODO send score to Phone
#TODO Padle saves last position and new position to give ball direction. 
