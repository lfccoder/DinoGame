import pygame
import time


class Obstacle(pygame.sprite.Sprite):

    bonus = 0
    width = 32
    height = 32
    posX = 0
    posY = 0
    speed = 0
    screen = None
    image = None
    hitbox = None
    def __init__(self, posX,posY,width,height,screen, image,speed):
        super().__init__()
        self.posX = posX
        self.posY = posY
        self.width = width
        self.height = height
        self.speed = speed
        self.screen = screen
        self.image = image
        self.hitbox = pygame.Rect(self.posX,self.posY,self.width,self.height)

    def update(self):
        self.hitbox = pygame.Rect(self.posX, self.posY, self.width, self.height)

    timer = 0
    timer += 1

    if timer > 3600:
        bonus += 1
        timer = 0



