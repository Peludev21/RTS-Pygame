import pygame

from lava import lava_group
from player import Player
import json
from world import World


class Main:
    def __init__(self):
        pygame.init()
        # Definimos las dimensiones de la ventana
        with open("levels/level1.json","r") as file:
            self.world_data = json.load(file)
        self.info = pygame.display.Info()
        self.current_w = self.info.current_w
        self.current_h = self.info.current_h
        self.width = 1536
        self.height = 864
        self.display = pygame.display.set_mode((self.current_w,self.current_h), pygame.FULLSCREEN)
        pygame.display.set_caption('Biblioteca de codigos')
        self.running = True

        self.clock = pygame.time.Clock()
        self.fps = 60

        # image y rect de el fondo
        self.image_bg = pygame.image.load('images/bg5.png')
        self.image_bg = pygame.transform.scale(self.image_bg,(self.width,self.height))
        self.rect_bg = self.image_bg.get_rect()

    def run(self):
        print(f"{self.height}x{self.width}")
        print(f"{self.info.current_h} x {self.info.current_w}")
        world = World(self.world_data,self.display)
        player1 = Player(self.display)
        while self.running:
            self.clock.tick(self.fps)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.display.blit(self.image_bg, self.rect_bg)
            keys = pygame.key.get_pressed()
            player1.update(keys, self.height, self.width)
            world.draw()
            lava_group.draw(self.display)
            player1.update(keys, self.height, self.width)
            lava_group.update()
            player1.draw()
        pygame.display.update()
    pygame.quit()

main = Main()
main.run()
