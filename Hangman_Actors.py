import pygame
pygame.init()
import random
import math
import subprocess
import sys
import Score_Manager
import json

# WINDOW
WIDTH, HEIGHT = 1000, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman_Countries")

# COLOUR
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (56,39,79)
LIGHT_BLUE = (202, 222, 237)
RED = (200, 50, 50)
GREEN = (50, 170, 90)
PURPLE=(219,188,223)
BEIGE=(245,239,235)
MAHAGONY=(88,71,56)
MOUNTAIN=(170,163,150)
TOBACCO=(181,158,125)
NAVY=(0,0,128)
CHERRY=(190,55,91)

#FONT
font = pygame.font.Font(None, 40)
font1 = pygame.font.SysFont("rockwell", 26,bold=True)
font2=pygame.font.SysFont("ink free",45,bold=True)
font3=pygame.font.SysFont("times new roman",28, bold=True)
font4=pygame.font.SysFont("monotype corsiva",40,bold=False, italic=True)
font5=pygame.font.SysFont("baskerville old face",28,bold=True)
font6=pygame.font.SysFont("baskerville old face",30,bold=True)
font7=pygame.font.SysFont("ink free",40,bold=True)
font8=pygame.font.SysFont("times new roman",32, bold=True)

#READING_FILE
file = open("dataaaa.txt", "r")
content = file.read()
file.close()
db = {}
exec(content, db)
actors= db["actors"]

#KEY_BOARD
keyboard = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
clock = pygame.time.Clock()

#WORD
w=random.choice(actors).upper()
guess=[]
mistakes=0
running=True
won=False

#GENERAL_OPTIONS
Home=pygame.draw.circle(window, BLACK, (190, 500), 43, 5)
Replay=pygame.draw.circle(window, BLACK, (340, 500), 43, 5)
Back=pygame.draw.circle(window,BLACK,(40,45),20,1)
screen=""

#SCORE
score = 0
total_score=0
score_added=False

#CONFETTI
confetti = []
for i in range(80):
    confetti.append([
        random.randint(0, WIDTH), # x
        random.randint(-HEIGHT, 0),  # y
        random.choice([RED, BLUE, LIGHT_BLUE, GREEN]), #colour
        random.uniform(2, 2.5), # fall speed
        random.uniform(-1, 1)   # sideways drift
    ])

#RUNNING
while running:
    window.fill(WHITE)
    
#BACKGROUND
    for x in range(0, WIDTH, 40):
        pygame.draw.line(window, LIGHT_BLUE, (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, 40):
        pygame.draw.line(window, LIGHT_BLUE, (0, y), (WIDTH, y), 1)

    #Back_Button
    gol=pygame.draw.circle(window,BLACK,(40,45),20,1)
    head=pygame.draw.polygon(window,BLACK,[(25,45),(35,35),(35,55)],0)
    tail=pygame.draw.rect(window,BLACK,(35,40,20,10),0)
        
#CATEGORY_BOX
    pygame.draw.rect(window, BLUE, (90, 20, 300, 50), 3, border_radius=10)
    pygame.draw.rect(window,WHITE,(91,21,298,48),border_radius=8)
    cat_text = font3.render("ACTORS", True, NAVY)
    window.blit(cat_text, (155, 30))
    
#SCORE_DISPLAY
    score_text = font3.render(f"Score: {score}", True, CHERRY)
    window.blit(score_text, (800,30))

#KEY_DETECT
    for event in pygame.event.get():
        #Home
        if event.type==pygame.MOUSEBUTTONDOWN:
            mouse_pos=event.pos
            if Home.collidepoint(mouse_pos):
                if screen=="won" or screen=="lost":
                    pygame.quit()
                    subprocess.run([sys.executable, "Main_Menu.py"])
                    sys.exit()
            #New_Match
            if Replay.collidepoint(mouse_pos):
                if screen=="won" or screen=="lost":
                    w = random.choice(actors).upper()
                    guess = []
                    mistakes = 0
                    won = False
                    screen = ""
                    score=0
                    score_added=False
            #Back
            if Back.collidepoint(mouse_pos):
                pygame.quit()
                subprocess.run([sys.executable, "Hangman_Category_Menu.py"])
                sys.exit()
                    
#SCORE
        if event.type == pygame.KEYDOWN and not won and mistakes < 6:
            letter = event.unicode.upper()
            if letter not in w and letter not in guess:
                mistakes+=1
                score-=5
            if letter in w and letter not in guess:
                score+=10
            if letter not in guess:
                guess.append(letter)

#EXIT
            if event.key==pygame.K_ESCAPE:
                running=False
        if event.type==pygame.QUIT:
            running=False
        if screen=="Main_Menu":
            running=False
            pygame.display.update()
            pygame.quit()
                    
#WORD_DISPLAY
    display = ""
    for ch in w:
        if ch == " ":
            display += "    "         
        elif not ch.isalpha():
            display += ch + " "     
        elif ch in guess:
            display += ch + " "
        else:
            display += "_ "
    text = font5.render(display, True, NAVY)
    window.blit(text, (60,135))

#WRONG_LETTER
    won = True
    for ch in w:
        if ch.isalpha() and ch not in guess:
            won = False
        if mistakes==6:
            won=False

#ON_SCREEN_KEYBOARD
    y_start=300
    x_start1=0
    for row in keyboard:
        x_start=60+x_start1
        for letter in row:
            if letter in guess and letter in w:
                pygame.draw.circle(window,GREEN,(x_start+9,y_start+15),18,3)
            elif letter in guess and letter not in w:
                pygame.draw.line(window, RED, (x_start, y_start), (x_start+17, y_start+29), 4)
                pygame.draw.line(window, RED, (x_start+15, y_start), (x_start, y_start+ 29), 4)            
            key_text = font1.render(letter, True, NAVY)
            window.blit(key_text, (x_start, y_start))
            x_start+=45
        y_start += 45
        x_start1+=25
                                   
#BODY_PARTS
    if mistakes >= 1: # head
        pygame.draw.circle(window, BLACK, (900, 190), 25)
    if mistakes >= 2: # body
        pygame.draw.line(window, BLACK, (900, 215), (900, 300), 5)
    if mistakes >= 3: # left arm
        pygame.draw.line(window, BLACK, (900, 240), (870, 270), 4)
    if mistakes >= 4: # right arm
        pygame.draw.line(window, BLACK, (900, 240), (930, 270), 4)
    if mistakes >= 5: # left leg
        pygame.draw.line(window, BLACK, (900, 300), (880, 360), 5)
    if mistakes >= 6: # right leg
        pygame.draw.line(window, BLACK, (900, 300), (920, 360), 5)
        
#STAND
    pygame.draw.line(window, BLACK, (650, 500), (850, 500), 6)
    pygame.draw.line(window, BLACK, (750, 500), (750, 120), 6)
    pygame.draw.line(window, BLACK, (750, 120), (900, 120), 6)
    pygame.draw.line(window, BLACK, (750, 170), (800, 120), 5)
    pygame.draw.line(window, BLACK, (900, 120), (900, 160), 4)
    
#LOST
    if mistakes == 6:
        screen="lost"
        #BG
        window.fill(WHITE)
        for x in range(0, WIDTH, 30):
            pygame.draw.line(window, LIGHT_BLUE, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 30):
            pygame.draw.line(window, LIGHT_BLUE, (0, y), (WIDTH, y), 1)
        #Back_Button
        gol=pygame.draw.circle(window,BLACK,(40,45),20,1)
        head=pygame.draw.polygon(window,BLACK,[(25,45),(35,35),(35,55)],0)
        tail=pygame.draw.rect(window,BLACK,(35,40,20,10),0)
        pygame.draw.arc(window, TOBACCO, (55,250,40,350),math.radians(270),math.radians(90),2)
        pygame.draw.line(window,TOBACCO, (75,250),(460,250),width=3)
        pygame.draw.arc(window, TOBACCO, (445,250,40,350),math.radians(90),math.radians(270),3)
        #Text
        win_text = font2.render("GAME OVER!", True, MAHAGONY)
        window.blit(win_text,(133,280))
        pygame.draw.rect(window, BLACK, (116, 35, 300, 50), 2, border_radius=20)
        cat_text3 = font5.render("ACTORS", True, BLUE)
        window.blit(cat_text3, (181, 50))
        word_text = font8.render("ANSWER: ", True, NAVY)
        window.blit(word_text,(45,140))
        ans=font8.render(w,True,NAVY)
        window.blit(ans,(205,140))
        #score
        if not score_added:
            Score_Manager.total_score += score
            Score_Manager.scores[Score_Manager.current_user] = Score_Manager.total_score
            with open("scores.json", "w") as f:
                json.dump(Score_Manager.scores, f)
            score_added=True
        pygame.draw.rect(window, (255, 200, 0), (130, 360, 45, 20), border_radius=5)
        pygame.draw.line(window, (255, 200, 0), (130,375), (150,385), 5)
        pygame.draw.line(window, (255, 200, 0), (173,375), (155,385), 5)
        pygame.draw.rect(window, (255, 200, 0), (145, 380, 15, 20))
        pygame.draw.rect(window, (255, 200, 0), (133, 400, 38, 10), border_radius=5)
        pygame.draw.line(window, (255, 200, 0), (152,395), (133,400), 5)
        pygame.draw.line(window, (255, 200, 0), (150,395), (169,400), 5)
        score_num = font5.render(str(score), True, BLACK)
        score_text=font6.render("SCORE: ", True, BLACK)
        t_score_num=font7.render(str(Score_Manager.total_score), True, BLACK)
        window.blit(score_num, (390, 375))
        window.blit(score_text,(270,375))
        window.blit(t_score_num,(180,370))
        #Home+replay
        pygame.draw.circle(window, BLACK, (190, 500), 43, 5)
        pygame.draw.circle(window, BLACK, (340, 500), 43, 5)
        pygame.draw.line(window,RED,(190,475),(160,490),12)
        pygame.draw.line(window,RED,(190,475),(220,490),12)
        pygame.draw.line(window,RED,(160,490),(220,490),9)
        pygame.draw.rect(window,RED,(170,479,40,47),25)
        pygame.draw.arc(window, RED, (310,470,60,60), 0.5, 5, 4)
        pygame.draw.line(window,RED,(360,490),(370,485),4)
        pygame.draw.line(window,RED,(360,490),(365,495),4)
        pygame.draw.line(window,RED,(365,495),(370,485),4)
        #Hangman+stand
        pygame.draw.circle(window, BLACK, (865, 180), 25)
        pygame.draw.line(window, BLACK, (880, 175), (880, 275), 4)
        pygame.draw.line(window, BLACK, (880, 190), (860, 240), 4)
        pygame.draw.line(window, BLACK, (880, 190), (900, 240), 4)
        pygame.draw.line(window, BLACK, (880, 275), (860, 355), 4)
        pygame.draw.line(window, BLACK, (880, 275), (910, 355), 4)
        
        pygame.draw.line(window, BLACK, (630, 500), (940, 500), 6)
        pygame.draw.line(window, BLACK, (730, 500), (730, 120), 6)
        pygame.draw.line(window, BLACK, (730, 120), (930, 120), 6)
        pygame.draw.line(window, BLACK, (730, 170), (780, 120), 5)
        pygame.draw.line(window, BLACK, (880, 120), (880, 160), 4)

#WON
    if won:
        screen="won"
        #BG
        window.fill(WHITE)
        for x in range(0, WIDTH, 30):
            pygame.draw.line(window, LIGHT_BLUE, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 30):
            pygame.draw.line(window, LIGHT_BLUE, (0, y), (WIDTH, y), 1)
        pygame.draw.arc(window, TOBACCO, (55,250,40,350),math.radians(270),math.radians(90),2)
        pygame.draw.line(window,TOBACCO, (75,250),(460,250),width=3)
        pygame.draw.arc(window, TOBACCO, (445,250,40,350),math.radians(90),math.radians(270),3)
        #Back_Button
        gol=pygame.draw.circle(window,BLACK,(40,45),20,1)
        head=pygame.draw.polygon(window,BLACK,[(25,45),(35,35),(35,55)],0)
        tail=pygame.draw.rect(window,BLACK,(35,40,20,10),0)
        #Confetti
        for c in confetti:
            pygame.draw.rect(window, c[2], (c[0], c[1], 10, 14))
            c[1] += c[3]    
            c[0] += c[4]    
            c[4] += random.uniform(-0.05, 0.05)
            if c[1] > HEIGHT:
                c[1] = random.randint(-50, 0)
                c[0] = random.randint(0, WIDTH)
                c[3]= random.randint(4, 7)          
                c[4] = random.uniform(-1.5, 1.5) 
        #Text
        win_text = font2.render("Well Done!", True, MAHAGONY)
        window.blit(win_text,(175,280))
        pygame.draw.rect(window, BLACK, (116, 35, 300, 50), 2, border_radius=20)
        cat_text3 = font5.render("ACTORS", True, BLUE)
        window.blit(cat_text3, (181, 50))
        word_text = font8.render("ANSWER: ", True, NAVY)
        window.blit(word_text,(45,140))
        ans=font8.render(w,True,NAVY)
        window.blit(ans,(205,140))
        #score
        if not score_added:
            Score_Manager.total_score += score
            Score_Manager.scores[Score_Manager.current_user] = Score_Manager.total_score
            with open("scores.json", "w") as f:
                json.dump(Score_Manager.scores, f)
            score_added=True
        pygame.draw.rect(window, (255, 200, 0), (130, 360, 45, 20), border_radius=5)
        pygame.draw.line(window, (255, 200, 0), (130,375), (150,385), 5)
        pygame.draw.line(window, (255, 200, 0), (173,375), (155,385), 5)
        pygame.draw.rect(window, (255, 200, 0), (145, 380, 15, 20))
        pygame.draw.rect(window, (255, 200, 0), (133, 400, 38, 10), border_radius=5)
        pygame.draw.line(window, (255, 200, 0), (152,395), (133,400), 5)
        pygame.draw.line(window, (255, 200, 0), (150,395), (169,400), 5)
        score_num = font5.render(str(score), True, BLACK)
        score_text=font6.render("SCORE: ", True, BLACK)
        t_score_num=font7.render(str(Score_Manager.total_score), True, BLACK)
        window.blit(score_num, (390, 375))
        window.blit(score_text,(270,375))
        window.blit(t_score_num,(180,370))
        #Home+replay
        pygame.draw.circle(window, BLACK, (190, 500), 43, 5)
        pygame.draw.circle(window, BLACK, (340, 500), 43, 5)
        pygame.draw.line(window,RED,(190,475),(160,490),12)
        pygame.draw.line(window,RED,(190,475),(220,490),12)
        pygame.draw.line(window,RED,(160,490),(220,490),9)
        pygame.draw.rect(window,RED,(170,479,40,47),25)
        pygame.draw.arc(window, RED, (310,470,60,60), 0.5, 5, 4)
        pygame.draw.line(window,RED,(360,490),(370,485),4)
        pygame.draw.line(window,RED,(360,490),(365,495),4)
        pygame.draw.line(window,RED,(365,495),(370,485),4)
        #Hangman+stand
        pygame.draw.circle(window, BLACK, (880, 320), 25)
        pygame.draw.line(window, BLACK, (880, 320), (880, 420), 4)
        pygame.draw.line(window, BLACK, (880, 380), (830, 320), 4)
        pygame.draw.line(window, BLACK, (880, 380), (930, 320), 4)
        pygame.draw.line(window, BLACK, (880, 420), (860, 500), 4)
        pygame.draw.line(window, BLACK, (880, 420), (915, 500), 4)
        pygame.draw.line(window, BLACK, (630, 500), (940, 500), 6)
        pygame.draw.line(window, BLACK, (730, 500), (730, 120), 6)
        pygame.draw.line(window, BLACK, (730, 120), (930, 120), 6)
        pygame.draw.line(window, BLACK, (730, 170), (780, 120), 5)
        pygame.draw.line(window, BLACK, (880, 120), (880, 160), 4)

    pygame.display.update()
    clock.tick(60)
pygame.quit()
