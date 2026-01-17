import pygame
pygame.init()
import random
import subprocess
import sys

#WINDOW
WIDTH,HEIGHT=1000,600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman_Home_Screen")
background_image=pygame.image.load('BG_4.jpg').convert()
background_image= pygame.transform.scale(background_image, (WIDTH, HEIGHT))
background_image_2=pygame.image.load('BG_1.1.png').convert()
background_image_2= pygame.transform.scale(background_image, (WIDTH, HEIGHT))

#COLOUR
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (56,39,79)
LIGHT_BLUE = (202, 222, 237)
GREEN = (76, 175, 80)
D_GREEN = (56, 142, 60)
DD_BLUE=(22, 36, 65)


#FONT
font=pygame.font.SysFont("ink free",50,bold=True)
font1=pygame.font.SysFont("times new roman",50,bold=False)
font2=pygame.font.SysFont("baskerville old face",40)
font3=pygame.font.SysFont("baskerville old face",60,bold=True)
font4=pygame.font.SysFont("rockwell extra bold",200,bold=True)

#CREATING_BUTTON
play=pygame.draw.polygon(window,BLACK,[(465,300),(465,395),(545,345)],0)
Exit=pygame.draw.rect(window,BLACK,(30,500,60,80),)
info=pygame.draw.circle(window,BLACK,(950,550),30)
pressed_button=""
current_screen=""

#RUNNING
clock = pygame.time.Clock()
running=True
while running:
    screen="Menu"
    window.blit(background_image,(0,0))
#BACKGROUND
    for x in range(0, WIDTH, 40):
        pygame.draw.line(window, LIGHT_BLUE, (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, 40):
        pygame.draw.line(window, LIGHT_BLUE, (0, y), (WIDTH, y), 1)
    title=font.render("ROCK PAPER SCISSOR",True,BLUE)
    window.blit(title,(250,50))
    title2=font4.render("SHOOT!!",True,BLUE)
    window.blit(title2,(210,100))

    for event in pygame.event.get():
    #Pressed_Button
        if event.type==pygame.MOUSEBUTTONDOWN:
            mouse_pos=event.pos
            if play.collidepoint(mouse_pos):
                import Rock_Paper_Scissors_Revamp
                running=False
            if info.collidepoint(mouse_pos):
                current_screen="Info"
            if Exit.collidepoint(mouse_pos):
                if current_screen=="Info":
                    current_screen="Menu"
                else:    
                    pygame.quit()
                    subprocess.run([sys.executable, "Choose_game.py"])
                    sys.exit()
            if play.collidepoint(mouse_pos):
                pressed_button="play"        
    #Exit
        if event.type == pygame.QUIT:
            running = False

#PLAY_BUTTON
    pygame.draw.circle(window,BLACK,(500,350),80,8)
    if pressed_button=="play":
        pygame.draw.polygon(window,D_GREEN,[(465,300),(465,395),(545,345)],0)
        pygame.draw.polygon(window,D_GREEN,[(470,305),(470,400),(550,350)],0)
    else:
        pygame.draw.polygon(window,D_GREEN,[(470,305),(470,400),(550,350)],0)
        pygame.draw.polygon(window,GREEN,[(465,300),(465,395),(545,345)],0)

#INFO_BUTTON
    pygame.draw.circle(window,BLACK,(950,550),30,4)
    letter=font1.render("i",True,BLACK)
    window.blit(letter,(943,525))
        
#EXIT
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
    pygame.draw.rect(window,BLACK,(90,530,30,20))

#INFO
    if current_screen=="Info":
        window.blit(background_image,(0,0))
        window.blit(font3.render("HOW TO PLAY",True,GREEN),(280,40))
        window.blit(font2.render("1 . This is a classic Rock, Paper, Scissors and Shoot! game",True,DD_BLUE),(50,110))
        window.blit(font2.render("2. You have 5 attempts in each round to beat the computer",True,DD_BLUE),(50,160))
        window.blit(font2.render("3. At ‘Shoot!’, make a clear gesture towards the camera",True,DD_BLUE),(100,210))
        window.blit(font2.render("4. Press ‘SPACE’ for another attempt.",True,DD_BLUE),(270,260))
        window.blit(font2.render("5. ⁠Delayed gestures and Ties are counted as attempts.",True,DD_BLUE),(100,310))
        window.blit(font2.render("6. Scores updated after every round ",True,DD_BLUE),(230,360))
        window.blit(font2.render("BEST OF LUCK!!",True,DD_BLUE),(350,410))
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
        pygame.draw.rect(window,BLACK,(90,530,30,20))


        
        

    pygame.display.update()
pygame.quit()


