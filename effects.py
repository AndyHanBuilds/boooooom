import assets
import pygame
import math
import random

class Effects:
    def __init__(self):
        self.shard_image = assets.load("shard", (8, 8), (150, 150, 150))
        self.fire_images = [assets.load("fire_1", (32, 32), (255, 0, 0)), assets.load("fire_2", (32, 32), (200, 0, 0)), assets.load("fire_3", (32, 32), (150, 0, 0))]
        self.shards_distance = 0
        self.fire_time = 0
        self.state = None
    def trigger(self, kind, pos):
        self.state = kind
        self.effect_pos = pos
        if self.state == "fire":
            self.fire_image = self.fire_images[0]
            self.fire_time = 0
        if self.state == "shatter":
            self.shards_distance = 0
    def update(self, dt):
        if dt % 4 == 0:
            if self.state == "fire":
                self.fire_image = self.fire_images[1]
                self.fire_images.append(self.fire_images.pop(0))
                self.fire_time += 1
            elif self.state == "shatter":
                self.shards_distance += 10
            return 0
        else: return dt
    def draw(self, screen):
        if self.state == "fire":
            screen.blit(self.fire_image, self.fire_image.get_rect(center=self.effect_pos))
        elif self.state == "shatter":
            cx, cy = self.effect_pos
            for i in range(12):
                angle_deg = i * 30
                angle_rad = math.radians(angle_deg)
                x = cx + self.shards_distance * math.cos(angle_rad)
                y = cy + self.shards_distance * math.sin(angle_rad)
                rotang = -angle_deg - 90
                rotated_img = pygame.transform.rotate(self.shard_image, rotang)
                rect = rotated_img.get_rect(center=(round(x), round(y)))
                screen.blit(rotated_img, rect)
    def finished(self):
        if self.state == "fire":
            if self.fire_time >= 180:
                return True
        elif self.state == "shatter":
            if self.shards_distance >= 1000:
                return True