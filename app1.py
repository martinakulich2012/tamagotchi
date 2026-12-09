import pygame

pygame.font.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("tamagotchi simulator method 2026 unpatched")

buttonone = pygame.Rect(30, 45, 100, 50)
buttontwo = pygame.Rect(30, 105, 100, 50)
buttonthree = pygame.Rect(30, 165, 100, 50)

screen.fill((30, 30, 30))
pygame.draw.rect(screen, (0, 200, 0), buttonone)
pygame.draw.rect(screen, (0, 200, 0), buttontwo)
pygame.draw.rect(screen, (0, 200, 0), buttonthree)
textone = pygame.font.SysFont(None, 24)
textsurface = textone.render("Feed", True, (255, 255, 255))
screen.blit(textsurface, (57, 55))
texttwo = pygame.font.SysFont(None, 24)
textsurface = texttwo.render("Play", True, (255, 255, 255))
screen.blit(textsurface, (63, 115))
textthree = pygame.font.SysFont(None, 24)
textsurface = textthree.render("Sleep", True, (255, 255, 255))
screen.blit(textsurface, (67, 175))
pygame.display.flip()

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
        self.hunger += 25

    def play(self):
        self.entertainment += 25

    def sleep(self):
        self.awakelevel += 25

pet = tamagotchi("dog", 100, 100, 100)
print(pet.name)

stattext = pygame.font.SysFont(None, 24)
textsurface = stattext.render("Pet Stats:", True, (255, 255, 255))
screen.blit(textsurface, (575, 10))
nametext = pygame.font.SysFont(None, 24)
textsurface = nametext.render("Name: " + pet.name, True, (255, 255, 255))
screen.blit(textsurface, (575, 30))
hungertext = pygame.font.SysFont(None, 24)
textsurface = hungertext.render("Hunger: " + str(pet.hunger), True, (255, 255, 255))
screen.blit(textsurface, (575, 50))
entertainmenttext = pygame.font.SysFont(None, 24)
textsurface = entertainmenttext.render("Entertainment: " + str(pet.entertainment), True, (255, 255, 255))
screen.blit(textsurface, (575, 70))
awaketext = pygame.font.SysFont(None, 24)
textsurface = awaketext.render("Hunger: " + str(pet.awakelevel), True, (255, 255, 255))
screen.blit(textsurface, (575, 90))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if buttonone.collidepoint(event.pos):
                pet.feed()
            if buttontwo.collidepoint(event.pos):
                pet.play()
            if buttonthree.collidepoint(event.pos):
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
        elif pet.hunger > 125 or pet.entertainment > 125 or pet.awakelevel > 125:
            print("ok no no no 125 is the limit")
            running = False
    pygame.time.delay(1000)
    textsurface = hungertext.render("Hunger: " + str(pet.hunger), True, (255, 255, 255))
    textsurface = entertainmenttext.render("Entertainment: " + str(pet.entertainment), True, (255, 255, 255))
    textsurface = awaketext.render("Hunger: " + str(pet.awakelevel), True, (255, 255, 255))
    pygame.display.flip()
    pet.hunger -= 2
    pet.entertainment -= 2
    pet.awakelevel -= 2
    print(pet.hunger, pet.entertainment, pet.awakelevel)