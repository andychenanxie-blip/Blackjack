import random
from operator import truediv

import pygame
pygame.font.init()
font = pygame.font.SysFont("Arial", 50)

from pygame import surface

mycards = []
dealercards = []
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"] * 4


def playerchoosecard():
    global cards
    newcard = random.choice(cards)
    mycards.append(newcard)
    cards.remove(newcard)

def dealerchoosecard():
    global cards
    newcard = random.choice(cards)
    dealercards.append(newcard)
    cards.remove(newcard)




def scorecards(deck):
    score = 0
    numaces = 0

    for i in deck:
        if i == "A":
            numaces += 1
            score += 1
        elif i in "JQK":
            score += 10
        else:
            score += int(i)

    for i in range(numaces):
        if score <= 11:
            score += 10

    return score
def drawcard(x,y,value,screen):
    textsurface = font.render(value, True, (255, 255, 255))
    image_rect = pygame.Rect(x,y,100,200)
    pygame.draw.rect(screen, (100,100,100), image_rect)
    pygame.draw.rect(screen, (255,0,0), (x, y, 90, 190))
    letter = value
    screen.blit(textsurface,image_rect)


