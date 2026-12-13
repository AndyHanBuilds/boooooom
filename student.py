import assets
import pygame
import random
import math

class Student:
    KNOB_LIMIT = 11
    SEQUENCES = [
        [
            {"name": "walk", "duration": 2.0, "fail":{"gravity":"drop_flask"}},
            {"name": "pour", "duration": 3.0, "fail":{"gravity":"drop_flask"}},
            {"name": "heat", "duration": 2.0, "fail":{"temperature":"fire"}},
            {"name": "place", "duration": 3.0, "fail":{"pressure":"fire"}},
        ],
        [
            {"name": "walk", "duration": 2.0, "fail":{"gravity":"drop_beaker"}},
            {"name": "pour", "duration": 2.0, "fail":{"pressure":"break_glass"}},
            {"name": "shake", "duration": 2.5, "fail":{"gravity":"break_glass", "pressure":"break_glass"}},
            {"name": "place", "duration": 1.5, "fail":{"gravity":"drop_beaker"}},
        ]
    ]
    PAUSE_DURATION = 5
    FAILURE_DURATION = {
        "fire": 2.5,
        "drop_flask": 1.5,
        "drop_beaker": 1.5,
        "break_glass": 1.5,
    }
    def __init__(self):
        self.reset_knobs = False
        self.pausing = True
        self.pause_timer = 0
        self.student_image = assets.load(
            "student", (144, 288), (255, 255, 255)
        )

        self.beaker_image = assets.load(
            "beaker", (64, 96), (255, 255, 255)
        )

        self.flask_image = assets.load(
            "flask_empty", (64, 96), (255, 255, 255)
        )

        self.beaker_broken_image = assets.load(
            "beaker_broken", (64, 96), (255, 255, 255)
        )

        self.flask_broken_image = assets.load(
            "flask_broken", (64, 96), (255, 255, 255)
        )

        self.flames = [
            assets.load(f"flame_{i}", (48, 48), (255, 255, 255))
            for i in range(1, 4)
        ]
        self.big_flames = [pygame.transform.scale(f, (96, 96)) for f in self.flames]
        self.student_x = 70
        self.student_y = 50
        self.start_x = 70
        self.end_x = 180

        self.beaker_pos = pygame.Vector2(310, 100)
        self.flask_start = pygame.Vector2(180, 100)
        self.flask_pos = self.flask_start.copy()
        self.knobs = {"temperature": 0, "pressure": 0, "gravity": 0}
        self.sequence = random.choice(self.SEQUENCES)
        self.action_index = 0
        self.action_timer = 0
        self.failure = None
        self.failure_timer = 0
        self.flask_broken = False
        self.beaker_broken = False
        self.fire_timer = 0
        self.fire_frame = 0
        self.flask_angle = 0
        self.rect = self.student_image.get_rect(topleft =(self.student_x, self.student_y))
    def set_knob_values(self, temperature, pressure, gravity):
        self.knobs = {"temperature": temperature, "pressure": pressure, "gravity": gravity}
    def current_action(self):
        if self.failure: return "failed"
        if self.action_index >= len(self.sequence):
            return "done"
        return self.sequence[self.action_index]["name"]
    def _check_failure(self):
        requirements = self.sequence[self.action_index]["fail"]
        for knob, value in self.knobs.items():
            if knob in requirements:
                if value < self.KNOB_LIMIT:
                    return None
            elif value != 0:
                return None
        return next(iter(requirements.values()))
    def _next_action(self):
        if self.sequence[self.action_index]["name"] == "walk":
            self.student_x = self.end_x
            self.flask_pos.x = self.flask_start.x + (self.end_x - self.start_x)
        self.action_index += 1
        self.action_timer = 0
        self.flask_angle = 0
        self.reset_knobs = True
        if self.action_index < len(self.sequence):   # no pause after the last action
            self.pausing = True
            self.pause_timer = 0
    def _trigger_failure(self, failure_type):
        self.failure = failure_type
        self.failure_timer = 0
        if failure_type in ("drop_flask", "break_glass"):
            self.flask_broken = True
            self.beaker_broken = True
        elif failure_type == "drop_beaker":
            self.beaker_broken = True
    def break_glass(self):
        self.flask_broken = True
        self.beaker_broken = True
    def failure_finished(self):
        return (self.failure is not None and
                self.failure_timer >= self.FAILURE_DURATION.get(self.failure, 1.5))
    def update(self, dt):
        self.fire_timer += dt
        if self.fire_timer >= 0.15:
            self.fire_timer = 0
            self.fire_frame = (self.fire_frame + 1) % len(self.flames)
        if self.failure:
            self.failure_timer += dt
            if self.failure == "fire":
                self.fire_timer += dt
                if self.fire_timer >= 0.15:
                    self.fire_timer = 0
                    self.fire_frame = (self.fire_frame + 1) % len(self.flames)
            return
        if self.action_index >= len(self.sequence):
            return

        if self.pausing:                      # no failure checks during a pause
            self.pause_timer += dt
            if self.pause_timer >= self.PAUSE_DURATION:
                self.pausing = False
            return

        action = self.sequence[self.action_index]
        self.action_timer += dt
        failure_type = self._check_failure()
        if failure_type:
            self._trigger_failure(failure_type)
            return
        if self.action_timer >= action["duration"]:
            self._next_action()
    def draw(self, screen):
        action = self.current_action()
        if action != "failed":
            self.flask_offset = pygame.Vector2(0,0)
            self.flask_angle = 0
            self.beaker_offset = pygame.Vector2(0,0)
        self.rect.topleft = (round(self.student_x), self.student_y)
        if action == "walk":
            t = self._smooth(self.action_timer / self.sequence[self.action_index]["duration"])
            self.student_x = self.start_x + (self.end_x - self.start_x) * t
            self.flask_pos.x = self.flask_start.x + (self.student_x - self.start_x)
            self.rect.topleft = (round(self.student_x), self.student_y)
            screen.blit(self.student_image, self.rect)
            self.draw_flask(screen)
            self.draw_beaker(screen)
        elif action == "pour":
            screen.blit(self.student_image, self.rect)
            self.draw_beaker(screen)
            duration = self.sequence[self.action_index]["duration"]
            t = self.action_timer/duration
            start = self.flask_pos.copy()
            target = pygame.Vector2(
                self.beaker_pos.x + 2,
                self.beaker_pos.y - 32 / 2
            )

            if t < 0.3:
                p = self._smooth(t / 0.3)
                pos = start.lerp(target, p)
                angle = 0

            elif t < 0.75:
                p = (t - 0.3) / 0.45
                pos = target
                angle = -90 * self._smooth(p)

            else:
                p = self._smooth((t - 0.75) / 0.25)
                pos = target.lerp(start, p)
                angle = -90 * (1 - p)
            
            self.flask_offset = pos- self.flask_pos
            self.flask_angle = angle

            self.draw_flask(
                screen,
                pos - self.flask_pos,
                angle=angle
            )
        elif action == "heat":
            screen.blit(self.student_image, self.rect)
            self.draw_flask(screen)
            self.draw_beaker(screen)
            if not self.pausing:
                screen.blit(self.flames[self.fire_frame], (self.beaker_pos.x+12, self.beaker_pos.y + 41))
        elif action == "shake":
            screen.blit(self.student_image, self.rect)
            shake = math.sin(self.action_timer * 18) * 6
            self.draw_beaker(screen, (shake, 0))
            self.draw_flask(screen)
            self.beaker_offset = pygame.Vector2(shake, 0)
        elif action == "seal":
            screen.blit(self.student_image, self.rect)
            self.draw_beaker(screen)
            t = self._smooth(self.action_timer/self.sequence[self.action_index]["duration"])
            self.draw_flask(screen, (35 * t, 0), -45 * t)
        elif action == "place":
            screen.blit(self.student_image, self.rect)
            t = self._smooth(self.action_timer/self.sequence[self.action_index]["duration"])
            self.draw_beaker(screen, (0, 25*t))
            self.draw_flask(screen)
            self.beaker_offset = pygame.Vector2(0, 25 * t)
        elif action == "done":
            screen.blit(self.student_image, self.rect)
            self.draw_beaker(screen)
            self.draw_flask(screen)
        elif action == "failed":
            screen.blit(self.student_image, self.rect)
            if self.failure == "fire":
                self.draw_beaker(screen)
                self.draw_flask(screen)
                grow = min(self.failure_timer/0.5, 1)
                size = int(48 + 64 * grow)
                flame = pygame.transform.scale(self.flames[self.fire_frame], (size, size))
                screen.blit(flame, flame.get_rect(midbottom=(self.beaker_pos.x + 36, self.beaker_pos.y + 89)))
            else:
                fall = min(self.failure_timer * 50, 25)
                if self.flask_broken:
                    self.draw_flask(screen, self.flask_offset + (0, fall), self.flask_angle)
                else:
                    self.draw_flask(screen, self.flask_offset, self.flask_angle)
                if self.beaker_broken:
                    self.draw_beaker(screen, self.beaker_offset + (0, fall))
                else:
                    self.draw_beaker(screen, self.beaker_offset)
    @staticmethod
    def _smooth(t):
        t = max(0, min(1, t))
        return t * t * (3 - 2 * t)
    def draw_flask(self, screen, pos=(0,0), angle=0):
        image = (self.flask_broken_image if self.flask_broken else self.flask_image)
        rotated = pygame.transform.rotate(image, angle)
        rect = rotated.get_rect(center=self.flask_pos + pygame.Vector2(pos))
        screen.blit(rotated, rect)
    def draw_beaker(self, screen, pos=(0,0)):
        image = (self.beaker_broken_image if self.beaker_broken else self.beaker_image)
        screen.blit(image,self.beaker_pos+pygame.Vector2(pos))