import pygame
import sys
pygame.init()
WITDH=600
HEIGHT=400
screen=pygame.display.set_mode((WITDH,HEIGHT))
pygame.display.set_caption("shapes")
sky_blue=(62,247,217)
lime_green=(43,255,0)

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.rect(screen,lime_green,(50,50,200,100))
    pygame.draw.rect(screen,sky_blue,(300,50,100,100))
    pygame.display.update()