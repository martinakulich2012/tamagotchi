import pygame

pygame.font.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("tamagotchi simulator method 2026 unpatched")

text = pygame.font.SysFont(None, 24)
textsurface = text.render("1: I Talk to the Wind", True, (255, 255, 255))
screen.blit(textsurface, (625, 10))
pygame.display.flip

hunger = 50
entertainment = 50
awakelevel = 50

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_1]:
                print("ok nice you fed it cool")
            if keys[pygame.K_2]:
                print("ok nice you played with it cool")
            if keys[pygame.K_3]:
                print("ok nice you put it to sleep cool")

class tamagotchi:
    def __init__(self, name, entertainment, awakelevel):
        self.name = name
        self.hunger = hunger
        self.entertainment = entertainment
        self.awakelevel = awakelevel

    def feed(self):
        self.hunger += 50

    def play(self):
        self.entertainment += 50

    def sleep(self):
        self.awakelevel += 50