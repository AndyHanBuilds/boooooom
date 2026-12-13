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
    font = pygame.font.Font(None, 22)
    screen = pygame.display.set_mode((width,height))
    clock = pygame.time.Clock()
    try_again_screen = assets.load('background', (width, height), (100, 100, 100))
    try_again_button = assets.load('try_again', (180, 50), (255, 255, 255))
    background = assets.load('background', (width, height), (255, 255, 255)), (0, 0)
    bench = assets.load('bench', (640, 380), (255, 255, 255)), (0, -13)

    def reset_game():
        return Effects(), Student(), "playing"
    
    effects, student, game_state = reset_game()
    knob1, knob2, knob3 = Knob('Temp', (50, 50), (255, 0, 0), (180, 275), screen), Knob('Pressure', (50, 50), (0, 255, 0), (315, 275), screen), Knob('Gravity', (50, 50), (0, 140, 255), (450, 275), screen)
    time_since_last_effect = 0

    knob_labels = [("Temp", knob1, (180, 275)),
        ("Pressure", knob2, (315, 275)),
        ("Gravity", knob3, (450, 275))]

    while True:
        t = clock.tick(60) / 1000  # Time since last frame (60 fps)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if game_state in ("fail", "pass") and event.type == pygame.MOUSEBUTTONDOWN:
                if try_again_button.get_rect(topleft=(width//2 - 100, height//2 + 25)).collidepoint(event.pos):
                    effects, student, game_state = reset_game()
                    knob1.reset()
                    knob2.reset()
                    knob3.reset()

            if game_state == "playing":
                knob1.handle_event(event)
                knob2.handle_event(event)
                knob3.handle_event(event)

        if game_state in ("fail", "pass"):
            screen.fill((0, 0, 0))
            text = font.render("You just made it someone's most memorable lab!" if game_state == "fail" else "That was booring ...", True, (255,255,255))
            screen.blit(try_again_screen, (0, 0))
            screen.blit(text, text.get_rect(midtop=(width//2, height//2 - 25)))
            screen.blit(try_again_button, (width//2 - 100, height//2 + 25))
        else:
            student.set_knob_values(knob1.value, knob2.value, knob3.value)
            student.update(t)
            if student.reset_knobs:
                student.reset_knobs = False
                knob1.reset()
                knob2.reset()
                knob3.reset()
            current_action = student.current_action()
            if current_action == "failed":
                if student.failure_finished():
                    game_state = "fail"
            elif current_action == "done":
                game_state = "pass"
            screen.fill((10,110,10))
            screen.blit(background[0], background[1])
            student.draw(screen)
            screen.blit(bench[0], bench[1])
            knob1.draw()
            knob2.draw()
            knob3.draw()
            for name, knob, (kx, ky) in knob_labels:
                text = font.render(f"{name}: {knob.value:.0f}", True, (255, 255, 255))
                screen.blit(text, text.get_rect(midtop=(kx, ky + 30)))
            if student.pausing:
                xs = [kx for _, _, (kx, ky) in knob_labels]
                ky = knob_labels[0][2][1]
                pause_rect = pygame.Rect(min(xs) - 45, ky - 38, max(xs) - min(xs) + 90, 100)
                pygame.draw.rect(screen, (0, 255, 0), pause_rect, 3, border_radius=8)
            effects.draw(screen)
            time_since_last_effect = effects.update(time_since_last_effect)
            time_since_last_effect += 1
            effects.finished()




        pygame.display.update()
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())