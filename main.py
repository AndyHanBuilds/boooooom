import asyncio
import pygame
import assets
from knobs import Knob
from effects import Effects
from student import Student
from sys import exit

width = 640
height = 360


async def main():
    pygame.init()
    screen = pygame.display.set_mode((width,height))
    clock = pygame.time.Clock()
    try_again_screen = assets.load('try_again_screen', (width, height), (255, 255, 255))
    try_again_button = assets.load('try_again_button', (200, 50), (255, 255, 255))

    def reset_game():
        return Effects(), Student(), "playing"
    
    effects, student, game_state = reset_game()
    knob1, knob2, knob3 = Knob('Temp', (50, 50), (255, 0, 0), (100, 300), screen), Knob('Pressure', (50, 50), (0, 255, 0), (300, 300), screen), Knob('Gravity', (50, 50), (0, 0, 255), (500, 300), screen)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if game_state in ("fail", "pass") and event.type == pygame.MOUSEBUTTONDOWN:
                if try_again_button.get_rect(center=(width//2, height//2)).collidepoint(event.pos):
                    effects, student, game_state = reset_game()
                    knob1.reset()
                    knob2.reset()
                    knob3.reset()

            if game_state == "playing":
                pass

        if game_state in ("fail", "pass"):
            screen.fill((0, 0, 0))
            screen.blit(try_again_screen, (0, 0))
            screen.blit(try_again_button, (width//2 - 100, height//2 - 25))
        else:
            screen.fill((10,110,10))
            screen.blit(assets.load('example', (100, 100), (255, 25, 0)), (270, 130))
            knob1.draw()
            knob2.draw()
            knob3.draw()




        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())