import pygame

def load(name, size, color):
    try:
        img = pygame.image.load(f'assets/{name}.png').convert_alpha()
        img = pygame.transform.scale(img, size) 
        img.fill(color, special_flags=pygame.BLEND_RGBA_MULT)

    except:
        img = pygame.Surface(size)
        img.fill(color)
        #img = img.convert_alpha()
    return img