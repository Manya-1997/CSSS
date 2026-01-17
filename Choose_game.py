import pygame
pygame.init()
import subprocess
import sys
import Score_Manager

#DISPLAY
WIDTH,HEIGHT=1000,600
window=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Choose agame")
background_image=pygame.image.load('BG_2.png').convert()

#COLURS
BLACK=(0,0,0)
WHITE=(255,255,255)
LAVENDER=(223, 197, 254)

#FONT
font1=pygame.font.SysFont("mistral ",50,bold=True)
font2=pygame.font.SysFont("times new roman",30,bold=True)

#GAME_BUTTON
hangman_image=pygame.image.load('Hangman_icon.png').convert()
hangman_image=pygame.transform.scale(hangman_image, (140, 150))
RPS_image=pygame.image.load('rock_icon.jpg').convert()
RPS_image=pygame.transform.scale(RPS_image, (140, 150))

#OPTIONS_SHAPE
HG=pygame.draw.rect(window,BLACK,(300,150,100,150),0)
RPS=pygame.draw.rect(window,BLACK,(550,150,100,150),0)
EXIT=pygame.draw.rect(window,BLACK,(30,500,60,70),0)
#RUNNING
running=True
clock = pygame.time.Clock()
while running:
    window.blit(background_image,(0,0))
    window.blit(hangman_image,(300,150))
    window.blit(RPS_image,(550,150))

    for event in pygame.event.get():
        if event.type==pygame.MOUSEBUTTONDOWN:
            mouse_pos=event.pos
            if HG.collidepoint(mouse_pos):
                running=False
                import Hangman_Mainscreen
                sys.exit()
            if RPS.collidepoint(mouse_pos):
                running=False
                import RPS_Menu
                sys.exit()
            if EXIT.collidepoint(mouse_pos):
                pygame.quit()
                subprocess.run([sys.executable, "Main_Menu.py"])
                sys.exit()
                
        #Exit
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE:
                running=False
        if event.type==pygame.QUIT:
            running=False
        #Frame
    pygame.draw.line(window,BLACK,(30,500),(30,580),3)
    pygame.draw.line(window,BLACK,(30,580),(90,580),3)
    pygame.draw.line(window,BLACK,(30,500),(90,500),3)
    pygame.draw.line(window,BLACK,(90,580),(90,570),3)
    pygame.draw.line(window,BLACK,(90,500),(90,530),3)
        #Door
    pygame.draw.line(window,BLACK,(30,500),(60,520),3)
    pygame.draw.line(window,BLACK,(60,520),(60,560),3)
    pygame.draw.line(window,BLACK,(30,580),(60,560),3)
        #Arrow
    pygame.draw.polygon(window,BLACK,[(75,550),(100,560),(100,520)],0)
    pygame.draw.rect(window,BLACK,(85,540,30,20),0)

    pygame.display.update()
    clock.tick(60)
pygame.quit()
