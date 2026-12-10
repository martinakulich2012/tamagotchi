import pygame

pygame.font.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("tamagotchi simulator method 2026 unpatched")

buttonone = pygame.Rect(30, 45, 100, 50)
buttontwo = pygame.Rect(30, 105, 100, 50)
buttonthree = pygame.Rect(30, 165, 100, 50)
textcover = pygame.Rect(575, 50, 150, 75)

screen.fill((0, 0, 0))
pygame.draw.rect(screen, (0, 200, 0), buttonone)
pygame.draw.rect(screen, (0, 200, 0), buttontwo)
pygame.draw.rect(screen, (0, 200, 0), buttonthree)
textone = pygame.font.SysFont(None, 24)
textsurface = textone.render("Feed +20", True, (255, 255, 255))
screen.blit(textsurface, (50, 55))
texttwo = pygame.font.SysFont(None, 24)
textsurface = texttwo.render("Play +20", True, (255, 255, 255))
screen.blit(textsurface, (50, 115))
textthree = pygame.font.SysFont(None, 24)
textsurface = textthree.render("Sleep +20", True, (255, 255, 255))
screen.blit(textsurface, (45, 175))
warningtext = pygame.font.SysFont(None, 18)
textsurface = warningtext.render("Make sure to not let anything go below 1 or above 125!", True, (255, 255, 255))
screen.blit(textsurface, (5, 25))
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
        self.hunger += 20

    def play(self):
        self.entertainment += 20

    def sleep(self):
        self.awakelevel += 20

pet = tamagotchi(input("Character name? "), 100, 100, 100)

stattext = pygame.font.SysFont(None, 24)
textsurface = stattext.render("Pet Stats:", True, (255, 255, 255))
screen.blit(textsurface, (575, 10))
nametext = pygame.font.SysFont(None, 24)
textsurface = nametext.render("Name: " + pet.name, True, (255, 255, 255))
screen.blit(textsurface, (575, 30))

petalive = True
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
    if pet.hunger < 0 or pet.entertainment < 0 or pet.awakelevel < 0 or pet.hunger > 125 or pet.entertainment > 125 or pet.awakelevel > 125:
        gameover = pygame.font.SysFont(None, 300)
        textsurface = hungertext.render("YOU LOSE :(", True, (255, 255, 255))
        screen.blit(textsurface, (300, 500))
        pygame.display.flip()
        petalive = False
    pygame.time.delay(1000)
    pygame.draw.rect(screen, (0, 0, 0), textcover)
    hungertext = pygame.font.SysFont(None, 24)
    textsurface = hungertext.render("Hunger: " + str(pet.hunger), True, (255, 255, 255))
    screen.blit(textsurface, (575, 50))
    entertainmenttext = pygame.font.SysFont(None, 24)
    textsurface = entertainmenttext.render("Entertainment: " + str(pet.entertainment), True, (255, 255, 255))
    screen.blit(textsurface, (575, 70))
    awaketext = pygame.font.SysFont(None, 24)
    textsurface = awaketext.render("Sleep: " + str(pet.awakelevel), True, (255, 255, 255))
    screen.blit(textsurface, (575, 90))
    if petalive == True: 
        pygame.display.flip()
        pet.hunger -= 4
        pet.entertainment -= 4
        pet.awakelevel -= 4