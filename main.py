import pygame
from sys import exit

width = 1280
height = 720
pygame.init()
screen = pygame.display.set_mode((width,height))
clock = pygame.time.Clock()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        screen.fill((0,0,0))

        #game code


        pygame.display.update()
        clock.tick(60)