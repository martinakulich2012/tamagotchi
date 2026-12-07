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

class tamagotchi:
    def __init__(self, name, hunger, entertainment, awakelevel):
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

pet = tamagotchi("dog", 100, 100, 100)

print(pet.name)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_1]:
                print("ok nice you fed it cool")
                pet.feed()
            if keys[pygame.K_2]:
                print("ok nice you played with it cool")
                pet.play()
            if keys[pygame.K_3]:
                print("ok nice you put it to sleep cool")
                pet.sleep()
        elif pet.hunger < 0:
            print("man, you forgot to feed your pet!")
            running = False
        elif pet.entertainment < 0:
            print("man, you forgot to play with your pet!")
            running = False
        elif pet.awakelevel < 0:
            print("man, you forgot to put your pet to sleep!")
            running = False
    pygame.time.delay(1000)
    pet.hunger -= 1
    pet.entertainment -= 1
    pet.awakelevel -= 1
    print(pet.hunger, pet.entertainment, pet.awakelevel)