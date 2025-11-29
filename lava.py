import pygame

class Lava(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__(self)
        self.image = pygame.image.load("images/map/tile5.png")
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
lava_group = pygame.sprite.Group