import pygame

class Map:
    def __init__(self,display):
        self.display = display
        self.tile_size = 64
        self.tile_graphics = {}
        self.num_tiles = 1
        self.matriz = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
        self.index = 0
        self.image = pygame.image.load("images/map/tile1.png")
        self.rect = self.image.get_rect()
        self.rect_bottom = 640

        for i in range (self.num_tiles):
            self.index += 1
            self.tile_graphics[self.index] = pygame.image.load(f'images/map/tile{self.index}.png').convert_alpha()
        self.index = 0


    def update(self):
        for i, fila in enumerate(self.matriz):
            for j, val in enumerate(fila):
                self.image = self.tile_graphics[val].convert()
                self.rect = self.image.get_rect()
                self.rect.right += j * self.tile_size
                print(self.rect.right)
    def draw(self):
        self.display.blit(self.image, self.rect)





