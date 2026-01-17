import pygame
pygame.init()
import time
import random
import subprocess
import Score_Manager
    
#DISPLAYY
width,height=1000,600
screen="Menu"
window=pygame.display.set_mode((width,height))
pygame.display.set_caption("Menu")
background_image=pygame.image.load('BG_1.jpg').convert()
background_image = pygame.transform.scale(background_image, (width, height))
background_image_2=pygame.image.load('BG_1.1.png').convert()
background_image_2 = pygame.transform.scale(background_image_2, (width, height))

#COLOURS
WHITE = (255,255,255)
BLACK=(0,0,0)
BLUE = (0, 0, 120)      
D_BLUE = (20, 40, 80)
LAVENDER=(223, 197, 254)
DD_BLUE=(22, 36, 65)
font = pygame.font.SysFont("times new roman", 50,bold=True)
title_font = pygame.font.SysFont("ink free", 100,bold=True)
font2=pygame.font.SysFont("baskerville old face",40)

#CREATING BUTTONS
start=pygame.draw.rect(window,BLUE,(350,200,300,60),border_radius=10)
info=pygame.draw.rect(window,BLUE,(350,300,300,60))
quit_=pygame.draw.rect(window,BLUE,(350,400,300,60))
exit_door=pygame.draw.rect(window,BLUE,(30,500,900,50))
pressed_button="" 

#RUNNING
running=True
clock = pygame.time.Clock()
while running:
#EXIT PART
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE:
                if screen=="info":
                    screen="Menu"
                else:
                    running=False
        if event.type==pygame.QUIT:
            if screen=="info":
                    screen="Menu"
            else:
                running=False
#OPTION PART
        if event.type==pygame.MOUSEBUTTONDOWN:
            mouse_pos=event.pos
            if start.collidepoint(mouse_pos):
                if screen=="Menu":
                    screen="Choose game"
            if info.collidepoint(mouse_pos):
                screen="info"
                pressed_button=info
            if quit_.collidepoint(mouse_pos):
                pressed_button=quit_
                running = False
#INFO_EXIT
            if exit_door.collidepoint(mouse_pos):
                if screen=="info":
                    screen="Menu"
                
#CREATING BUTTON SHAPE AND FONT
    if screen=="Menu":
        window.blit(background_image,(0,0))
        title= title_font.render("MENU", True, WHITE)
        window.blit(title,(360,60))
        if pressed_button==start:
            pygame.draw.rect(window,D_BLUE,(360,200,300,60),border_radius=10)
        else:
            pygame.draw.rect(window,BLUE,(360,200,300,60),border_radius=10)
        window.blit(font.render("START",True, WHITE), (430, 200))
        if pressed_button==info:
            pygame.draw.rect(window,D_BLUE,(310,300,400,60),border_radius=10)
        else:
            pygame.draw.rect(window,BLUE,(310,300,400,60),border_radius=10)
        window.blit(font.render("INFORMATION",True, WHITE), (330, 300))
        if pressed_button==quit_:
            pygame.draw.rect(window,D_BLUE,(360,400,300,60),border_radius=10)
        else:
            pygame.draw.rect(window,BLUE,(360,400,300,60),border_radius=10)
        window.blit(font.render("QUIT",True, WHITE), (445, 400))

    elif screen=="info":
        #window=pygame.display.set_mode((800,500))
        window.blit(background_image_2,(0,0))
        window.blit(font2.render("Welcome to the Game",True,DD_BLUE),(350,40))
        window.blit(font2.render("This game has been designed by Anahita",True,DD_BLUE),(202,110))
        window.blit(font2.render("Singh and Manya Aggarwal. The game",True,DD_BLUE),(240,160))
        window.blit(font2.render("consists of two sub games-Hangman and Rock",True,DD_BLUE),(190,210))
        window.blit(font2.render("Paper Scissors- with a collective point system to",True,DD_BLUE),(170,260))
        window.blit(font2.render("give the player a sense of competitiveness and fun.",True,DD_BLUE),(100,310))
        window.blit(font2.render("Rest you will know as you play",True,DD_BLUE),(300,360))
        window.blit(font2.render("BEST OF LUCK!!",True,DD_BLUE),(350,410))
        #Exit
            #Frame
        pygame.draw.line(window,BLACK,(30,500),(30,580),3)
        pygame.draw.line(window,BLACK,(30,580),(90,580),3)
        pygame.draw.line(window,BLACK,(30,500),(90,500),3)
        pygame.draw.line(window,BLACK,(90,580),(90,565),3)
        pygame.draw.line(window,BLACK,(90,500),(90,515),3)
            #Door
        pygame.draw.line(window,BLACK,(30,500),(60,520),3)
        pygame.draw.line(window,BLACK,(60,520),(60,560),3)
        pygame.draw.line(window,BLACK,(30,580),(60,560),3)
            #Arrow
        pygame.draw.polygon(window,BLACK,[(80,540),(100,560),(100,520)],0)
        pygame.draw.rect(window,BLACK,(90,530,30,20),0)

    elif screen=="Choose game":
            import Choose_game
            screen="Menu"
            
    pygame.display.update()
    clock.tick(60)
pygame.quit()
