import pygame
from player import Player
from map import Map


class Main:
    def __init__(self):
        pygame.init()
        # Definimos las dimensiones de la ventana
        self.width = 640
        self.height = 640
        self.display = pygame.display.set_mode((self.width,self.height))
        pygame.display.set_caption('Biblioteca de codigos')
        self.running = True

        self.clock = pygame.time.Clock()
        self.fps = 60

        # image y rect de el fondo
        self.image_bg = pygame.image.load('images/bg5.png')
        self.rect_bg = self.image_bg.get_rect()


    def run(self):
        player1 = Player(self.display)
        map1 = Map(self.display)
        while self.running:
            self.clock.tick(self.fps)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.display.blit(self.image_bg, self.rect_bg)
            keys = pygame.key.get_pressed()
            player1.update(keys, self.height, self.width)
            map1.update()
            map1.draw()
            player1.draw()


        pygame.display.update()
    pygame.quit()

main = Main()
main.run()
