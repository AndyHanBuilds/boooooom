import pygame
import assets

class Knob:
    def __init__(self, name, size, color, position, surface):
        self.image = assets.load("knob", size, color)
        self.rect = self.image.get_rect(center=position)
        self.surface = surface
        self.surface.blit(self.image, self.rect)
        self.value = 0 # (any number from 0 to 11)
        self.draw()

    def reset(self):
        self.value = 0
        self.draw()

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.value = (self.value + 1) % 12
                self.draw()

    def draw(self):
        rotated_image = pygame.transform.rotate(self.image, -180 -self.value * 30)
        rotated_rect = rotated_image.get_rect(center=self.rect.center)
        self.surface.blit(rotated_image, rotated_rect)