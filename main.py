import asyncio
import pygame
import assets
from sys import exit

width = 640
height = 360
pygame.init()
screen = pygame.display.set_mode((width,height))
clock = pygame.time.Clock()

async def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        screen.fill((10,110,10))
        screen.blit(assets.load('example', (100, 100), (255, 25, 0)), (270, 130))
        #game code

        await asyncio.sleep(0)
        pygame.display.update()
        clock.tick(60)


if __name__ == "__main__":
    asyncio.run(main())