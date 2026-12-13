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
    try_again_screen = assets.load('background', (width, height), (100, 100, 100))
    try_again_button = assets.load('try_again', (200, 180), (255, 0, 255))
    background = assets.load('background', (width, height), (255, 255, 255)), (0, 0)
    bench = assets.load('bench', (640, 380), (255, 255, 255)), (0, -13)

    # knob + student action combo to disaster mapping
    DISASTERS = {
        ("Temp", "fire"): "fire",
        ("Pressure", "seal"): "implode",
        ("Gravity", "pour"): "shatter"
    }

    def reset_game():
        return Effects(), Student(), "playing"
    
    effects, student, game_state = reset_game()
    knob1, knob2, knob3 = Knob('Temp', (50, 50), (255, 0, 0), (180, 275), screen), Knob('Pressure', (50, 50), (0, 255, 0), (315, 275), screen), Knob('Gravity', (50, 50), (0, 0, 255), (450, 275), screen)
    time_since_last_effect = 0

    while True:
        t = clock.tick(60) / 1000  # Time since last frame (60 fps)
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
                
                # student.update(t)
                # current_action = student.get_action()

                #guilty till proven innocent 
                game_state = "fail"
                #temperature
                if knob1.value == 11 and (knob1.name, current_action) in DISASTERS:
                    pass
                #pressure -> implosion
                elif knob2.value == 11 and (knob2.name, current_action) in DISASTERS:
                    student.break_glass()

                #gravity -> shatter
                elif knob3.value == 11 and (knob3.name, current_action) in DISASTERS:
                    student.break_glass()
                else:
                    game_state = "playing"

        if game_state in ("fail", "pass"):
            screen.fill((0, 0, 0))
            screen.blit(try_again_screen, (0, 0))
            screen.blit(try_again_button, (width//2 - 100, height//2 - 125))
        else:
            screen.fill((10,110,10))
            screen.blit(background[0], background[1])
            screen.blit(bench[0], bench[1])
            knob1.draw()
            knob2.draw()
            knob3.draw()
            effects.draw(screen)
            # student.draw(screen)
            time_since_last_effect = effects.update(time_since_last_effect)
            time_since_last_effect += 1
            effects.finished()




        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())