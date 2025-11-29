import pygame
from lava import Lava, lava_group


class World:
    def __init__(self,data,display):
        dirt_img = pygame.image.load('images/map/tile4.png')
        grass_img = pygame.image.load('images/map/tile1.png')
        ice_img = pygame.image.load('images/map/tile5.png')
        self.display = display
        self.tile_size = 40
        self.tile_list = []
        row_count = 0
        for row in data:
            col_count = 0
            for tile in row:
                if tile == 1 or tile == 2 or tile == 3:
                    images = {1: grass_img, 2: dirt_img, 3: ice_img}
                    img = pygame.transform.scale(images[tile], (self.tile_size, self.tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * self.tile_size
                    img_rect.y = row_count * self.tile_size
                    tile = (img, img_rect)
                    self.tile_list.append(tile)
                elif tile == 3:
                    lava = Lava(col_count * self.tile_size, row_count * self.tile_size + (self.tile_size // 2))
                    lava_group.add(lava)

                col_count += 1
            row_count += 1
    def draw(self):
        for tile in self.tile_list:
            self.display.blit(tile[0], tile[1])