import pygame
from world import World

class Player:
    def __init__(self, display):
        self.images_right = []
        self.images_left = []
        self.counter = 0
        self.index = 0
        self.direction = 0


        # Bucle para agregar las imagenes a sus respectivas listas
        for num in range(1, 3):
            img_right = pygame.image.load(f"images/player/player{num}_oso.png")
            img_right = pygame.transform.scale(img_right, (56,93))
            img_left = pygame.transform.flip(img_right, True, False)
            self.images_right.append(img_right)
            self.images_left.append(img_left)

        self.image = self.images_right[self.index]
        self.jumped = False

        self.speed = 3
        self.direction_x = 1
        self.direction_y = 1
        self.gravity = 0
        self.width = self.image.get_width()
        self.height = self.image.get_height()

        self.rect = self.images_right[self.index].get_rect()
        self.rect.right = 200
        self.rect.bottom = 640 - 64
        self.display = display
    def update(self,keys, height, width):
        walk_speed = 10
        self.gravity += 1
        self.rect.bottom += self.gravity
        if self.gravity >= 10:
            self.gravity = 10
        if self.rect.right > width:
            self.rect.right = width
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.bottom > height - 105:
            self.rect.bottom = height - 105
            self.jumped = False
        if keys[pygame.K_SPACE] and self.jumped == False:
            self.gravity = -15
            self.jumped = True

        if keys[pygame.K_d]:
            self.rect.right += self.speed
            self.direction = 1
            self.counter += 1
            if self.rect.right > width:
                self.rect.right = width


        if keys[pygame.K_a]:
            self.rect.left -= self.speed
            self.direction = -1
            self.counter += 1
            if self.rect.left < 0:
                self.rect.left = 0

        if self.counter > walk_speed:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images_right):
                self.index = 0
            if self.direction == 1:
                self.image = self.images_right[self.index]
            else:
                self.image = self.images_left[self.index]

    def draw(self):
        self.display.blit(self.image, self.rect)

