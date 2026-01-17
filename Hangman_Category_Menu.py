import pygame
pygame.init()
import random
import time
import subprocess
import sys

#DISPLAYY
WIDTH,HEIGHT=1000,600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman_Home_Screen")
background_image=pygame.image.load('BG_3.png').convert()

#COLOUR
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (56,39,79)
LIGHT_BLUE = (202, 222, 237)
GREEN = (76, 175, 80)
D_GREEN = (56, 142, 60)

#FONT
font=pygame.font.SysFont("ink free",100,bold=True)

#CREATING BUTTONS
MOVIE=pygame.draw.rect(window,BLUE,(330,220,340,120),border_radius=10)
ACTOR=pygame.draw.rect(window,BLUE,(595,55,340,120),border_radius=10)
COUNTRY=pygame.draw.rect(window,BLUE,(65,55,340,120),border_radius=10)
BACK=pygame.draw.circle(window,BLACK,(40,45),20,1)
pressed_button=""

#RUNNING
clock = pygame.time.Clock()
running=True
while running:
#BACKGROUND
    window.blit(background_image,(0,0))
    #Back_Button
    gol=pygame.draw.circle(window,BLACK,(40,45),20,1)
    head=pygame.draw.polygon(window,BLACK,[(25,45),(35,35),(35,55)],0)
    tail=pygame.draw.rect(window,BLACK,(35,40,20,10),0)
    
#EXIT PART
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE:
                running=False
        if event.type==pygame.QUIT:
            running=False   
#OPTION PART
        if event.type==pygame.MOUSEBUTTONDOWN:
            mouse_pos=event.pos
            if MOVIE.collidepoint(mouse_pos):
                pressed_button=MOVIE
                import Hangman_Movie.py
                sys.exit()
                break
            pygame.quit()
            if ACTOR.collidepoint(mouse_pos):
                pressed_button=ACTOR
                import Hangman_Actors.py
                sys.exit()
                break
            pygame.quit()
            if COUNTRY.collidepoint(mouse_pos):
                pressed_button=COUNTRY
                import Hangman_Countries.py
                sys.exit()
                break
            pygame.quit()
            if BACK.collidepoint(mouse_pos):
                pygame.quit()
                subprocess.run([sys.executable, "Hangman_Mainscreen.py"])
                sys.exit() 
                
#BUTTON_DESIGN
    pygame.display.update()
    clock.tick(60)
pygame.quit()

