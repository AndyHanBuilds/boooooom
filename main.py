import asyncio
import pygame
import assets
from knobs import Knob
from effects import Effects
from student import Student
from sys import exit



async def main():
    width = 640
    height = 360
    pygame.init()
    screen = pygame.display.set_mode((width,height))
    clock = pygame.time.Clock()
    try_again_screen = assets.load('try_again_screen', (width, height), (255, 255, 255))
    try_again_button = assets.load('try_again_button', (200, 50), (255, 0, 255))
    example = assets.load('example', (100, 100), (255, 25, 0)), (270, 130)
    def reset_game():
        return Effects(), Student(), "playing"
    
    effects, student, game_state = reset_game()
    knob1, knob2, knob3 = Knob('Temp', (50, 50), (255, 0, 0), (100, 300), screen), Knob('Pressure', (50, 50), (0, 255, 0), (300, 300), screen), Knob('Gravity', (50, 50), (0, 0, 255), (500, 300), screen)
    time_since_last_effect = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if game_state in ("fail", "pass") and event.type == pygame.MOUSEBUTTONDOWN:
                if try_again_button.get_rect(topleft=(width//2 - 200, height//2 - 25)).collidepoint(event.pos):
                    effects, student, game_state = reset_game()
                    knob1.reset()
                    knob2.reset()
                    knob3.reset()

            if game_state == "playing":
                knob1.handle_event(event)
                knob2.handle_event(event)
                knob3.handle_event(event)

                # for testing purposes, let's say clicking the example image (centered) ends the game
                if event.type == pygame.MOUSEBUTTONDOWN:
                    example_rect = example[0].get_rect(topleft=example[1])
                    if example_rect.collidepoint(event.pos):
                        effects.trigger("shatter", example_rect.center)

        if game_state in ("fail", "pass"):
            screen.fill((0, 0, 0))
            screen.blit(try_again_screen, (0, 0))
            screen.blit(try_again_button, (width//2 - 200, height//2 - 25))
        else:
            screen.fill((10,110,10))
            screen.blit(example[0], example[1])
            knob1.draw()
            knob2.draw()
            knob3.draw()
            effects.draw(screen)
            time_since_last_effect = effects.update(time_since_last_effect)
            time_since_last_effect += 1
            effects.finished()




        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())