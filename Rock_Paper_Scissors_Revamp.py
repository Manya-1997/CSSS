import random
import time
import pygame
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import os
import sys
import subprocess
import Score_Manager

# FILES
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_MENU_FILE = os.path.join(BASE_DIR, 'Main_Menu.py')
IMAGES_DIR = os.path.join(BASE_DIR, 'images')
HAND_LANDMARKER_TASK = os.path.join(BASE_DIR, 'hand_landmarker.task')

# PYGAME SETUP
pygame.init()
WIDTH = 1000
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock...Paper...Scissors...SHOOT!")
clock = pygame.time.Clock()
running = True
bg = pygame.image.load(os.path.join(IMAGES_DIR, 'bg2.jpg'))

#ASSIGNING MEDIAPIPE FUNCTIONS
base_options = python.BaseOptions(model_asset_path = HAND_LANDMARKER_TASK)     #points to pre-trained hand model 
options = vision.HandLandmarkerOptions(base_options = base_options, num_hands = 1)
hand_detector = vision.HandLandmarker.create_from_options(options)     #loads neural network into memory

#VIDEO CAPTURE
vid_height = 190
vid_width = 330
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open camera")
    exit()

#HAND CONNECTIONS
connections = [
    (0, 1), (1, 2), (2, 3), (3, 4),       #thumb
    (0, 5), (5, 6), (6, 7), (7, 8),       #index
    (0, 9), (9, 10), (10, 11), (11, 12),       #middle
    (0, 13), (13, 14), (14, 15), (15, 16),     #ring
    (0, 17), (17, 18), (18, 19), (19, 20)      #pinky
]

#FONTS
font = pygame.font.SysFont('Optima', 60, bold=True)
font_small = pygame.font.SysFont('Optima', 40, bold=True)
font_smaller = pygame.font.SysFont('Optima', 15, bold=True)

#KEY CONTROL VARIABLES
gesture_printed = False         #ensures only one gesture is printed per round
gesture = ""                      #user's gesture

start_time = time.time()             #track elapsed time
computer = random.choice(['ROCK', 'PAPER', 'SCISSORS'])        

score = 0
user_score = 0
computer_score = 0
score_updated = False

attempts = 5
attempts_updated = False

timed_out = False                   #prevents gesture detection after timeout

#GESTURE IMAGES
paper = pygame.image.load(os.path.join(IMAGES_DIR, 'paper.png'))
paper = pygame.transform.scale(paper, (150, 170))
rock = pygame.image.load(os.path.join(IMAGES_DIR, 'rock.png'))
rock = pygame.transform.scale(rock, (150, 170))
scissors = pygame.image.load(os.path.join(IMAGES_DIR, 'scissors.png'))
scissors = pygame.transform.scale(scissors, (150, 170))

#CONFETIIIII
confetti_list = []
for i in range(100):
      confetti_list.append([
            random.randint(0, 1000),   # x position
            random.randint(0, 350),    # y position
            random.choice(['red', 'green', 'blue', 'yellow', 'purple', 'orange']),  # color
            random.uniform(7, 10),   # speed
            random.uniform(-1, 1)   # horizontal drift
            ])

#BUTTONS
mouse_down = False

home = pygame.image.load(os.path.join(IMAGES_DIR, 'home_button.png'))
home = pygame.transform.scale(home, (65, 65))
home_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 5, 65, 65)
play_again = pygame.image.load(os.path.join(IMAGES_DIR, 'play_again_button.png'))
play_again = pygame.transform.scale(play_again, (65, 65))
play_again_rect = pygame.Rect(WIDTH // 2 + 40, HEIGHT // 2 + 5, 65, 65) 

#MAIN LOOP
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:          #if quitting the game
            running = False
        
        if attempts == 0:       #works only when round has ended
            if event.type == pygame.MOUSEBUTTONUP:
                if home_rect.collidepoint(pygame.mouse.get_pos()):
                    cap.release()
                    pygame.quit()
                    subprocess.Popen([sys.executable, MAIN_MENU_FILE])
                    sys.exit()

                if play_again_rect.collidepoint(pygame.mouse.get_pos()):   #reset all variables for new round
                    attempts = 5
                    attempts_updated = False
                    start_time = time.time()
                    gesture_printed = False
                    timed_out = False
                    user_score = 0
                    computer_score = 0
                    score_updated = False
                    final_score_updated = False
                    computer = random.choice(['ROCK', 'PAPER', 'SCISSORS'])

    screen.fill("white")
    screen.blit(bg, (0, 0))

    #video capture
    success, img = cap.read()
    if not success:
        break

    img = cv2.resize(img, (vid_width, vid_height))
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format = mp.ImageFormat.SRGB, data = imgRGB)    #opencv numpy array to mediapipe compatible image
    result = hand_detector.detect(mp_image)                                          

    elapsed_time = time.time() - start_time

    if result.hand_landmarks:            #game loop if hand is detected
        hand = result.hand_landmarks[0]                              
        for hand in result.hand_landmarks:
            points = []
            for landmark in hand:
                h, w, _ = imgRGB.shape
                cx, cy = int(landmark.x * w), int(landmark.y * h)
                cv2.circle(imgRGB, (cx, cy), 3, (255, 255, 255), -1)   #draws hand landmarks on video feed

                points.append((cx, cy))
            
            for start, end in connections:
                cv2.line(imgRGB, points[start], points[end], (255, 255, 255), 1)      #draws hand connections

        #determining which fingers are up
        user_finger_is_up={}
        tips=[8,12,16,20]              #landmark indices for finger tips and mids
        mids=[6,10,14,18]
        for f in range(4):
            tip_y = hand[tips[f]].y
            mid_y = hand[mids[f]].y
            if tip_y < mid_y:
                user_finger_is_up[f] = True
            else:
                user_finger_is_up[f] = False
        
        #determining user gesture
        if elapsed_time >= 4 and not timed_out:
            if not gesture_printed and user_finger_is_up[0] and user_finger_is_up[1] and user_finger_is_up[2] and user_finger_is_up[3]:
                gesture = "PAPER"
                gesture_printed = True

            elif not gesture_printed and user_finger_is_up[0] and user_finger_is_up[1] and not user_finger_is_up[2] and not user_finger_is_up[3]:
                gesture = "SCISSORS"
                gesture_printed = True

            elif not gesture_printed and not user_finger_is_up[0] and not user_finger_is_up[1] and not user_finger_is_up[2] and not user_finger_is_up[3]:
                gesture = "ROCK"
                gesture_printed = True

    img_surface = pygame.surfarray.make_surface(np.rot90(imgRGB))     #blitting video camera feed
    screen.blit(img_surface, (0, 0))

    #all display text
    points_text = font_smaller.render("Points: " + str(score), True, (0, 0, 0))
    attempts_text = font_smaller.render("Attempts Left: " + str(attempts), True, (0, 0, 0))
    user_score_text = font_smaller.render("Your Score: " + str(user_score), True, (0, 0, 0))
    computer_score_text = font_smaller.render("Computer Score: " + str(computer_score), True, (0, 0, 0))

    rock_text = font.render("Rock...", True, (0, 0, 0))
    paper_text = font.render("Paper...", True, (0, 0, 0))
    scissors_text = font.render("Scissors...", True, (0, 0, 0))
    shoot_text = font.render("SHOOT!", True, (255, 0, 0))

    win_text = font.render("You Win!", True, (0, 255, 0))
    lose_text = font.render("You Lose!", True, (255, 0, 0))
    tie_text = font.render("Tie!", True, (255, 188, 0))

    retry_text = font.render("Retry, Timed Out!", True, (255, 128, 0))
    continue_text = font_smaller.render("Press SPACE to continue", True, (0, 0, 0))

    screen.blit(points_text, (WIDTH - 100, 15))
    screen.blit(attempts_text, (WIDTH // 2 - 50, HEIGHT - 60))
    screen.blit(user_score_text, (120, 200))
    screen.blit(computer_score_text, (WIDTH - 240, 200))

    #if round is active
    if attempts > 0:
        if not gesture_printed:            #display text based on elapsed time
            if elapsed_time < 1:
                screen.blit(rock_text, (WIDTH // 2 - 100, 150))
            elif elapsed_time < 2:
                screen.blit(rock_text, (WIDTH // 2 - 100, 150))
                screen.blit(paper_text, (WIDTH // 2 - 100, 210))
            elif elapsed_time < 3:
                screen.blit(rock_text, (WIDTH // 2 - 100, 150))
                screen.blit(paper_text, (WIDTH // 2 - 100, 210))
                screen.blit(scissors_text, (WIDTH // 2 - 100, 270))
            elif elapsed_time < 4.05:
                screen.blit(rock_text, (WIDTH // 2 - 100, 150))
                screen.blit(paper_text, (WIDTH // 2 - 100, 210))
                screen.blit(scissors_text, (WIDTH // 2 - 100, 270))
                screen.blit(shoot_text, (WIDTH // 2 - 100, 330))
            else:
                screen.blit(retry_text, (WIDTH // 2 - 230, 220))
                screen.blit(continue_text, (420, 520))
                timed_out = True
                if not attempts_updated:
                    attempts -= 1
                    attempts_updated = True
        else:        
            if computer == "ROCK":
                screen.blit(rock, (WIDTH - 250, 20))
            elif computer == "PAPER":
                screen.blit(paper, (WIDTH - 250, 20))
            elif computer == "SCISSORS":
                screen.blit(scissors, (WIDTH - 250, 20))
        
            if not score_updated:
                if gesture == computer:
                    pass  # tie - no score change
                elif (gesture == "ROCK" and computer == "SCISSORS") or \
                    (gesture == "PAPER" and computer == "ROCK") or \
                    (gesture == "SCISSORS" and computer == "PAPER"):
                    user_score += 1
                else:
                    computer_score += 1
                score_updated = True
        
            if not attempts_updated:
                attempts -= 1
                attempts_updated = True

            screen.blit(continue_text, (420, 520))

        if pygame.key.get_pressed()[pygame.K_SPACE] and attempts > 0:      #new attempt if round has not ended
            start_time = time.time()                                             #and attempt has been made
            attempts_updated = False
            gesture_printed = False
            timed_out = False
            score_updated = False
            final_score_updated = False
            computer = random.choice(['ROCK', 'PAPER', 'SCISSORS'])
    
    if attempts == 0:                   #if round has ended
        if user_score > computer_score:
            final_text = font.render("You Win!", True, (0, 255, 0))

            for c in confetti_list:
                pygame.draw.rect(screen, c[2], (c[0], c[1], 6, 10))
                c[1] += c[3]  # update y position
                c[0] += c[4]  # update x position
                # Reset confetti that falls off screen
                if c[1] > HEIGHT:
                    c[0] = random.randint(0, 1000)
                    c[1] = random.randint(-150, 0)
                    c[3] = random.uniform(7, 10)
                    c[4] = random.uniform(-1, 1)
        elif user_score < computer_score:
            final_text = font.render("You Lose!", True, (255, 0, 0))
        else:
            final_text = font.render("It's a Tie!", True, (255, 188, 0))

        if not final_score_updated:
                score += user_score - computer_score
                final_score_updated = True

        if computer == "ROCK":                             #keep displaying computer's last gesture
                screen.blit(rock, (WIDTH - 250, 20))
        elif computer == "PAPER":
                screen.blit(paper, (WIDTH - 250, 20))
        elif computer == "SCISSORS":
                screen.blit(scissors, (WIDTH - 250, 20))

        screen.blit(final_text, (WIDTH // 2 - 120, HEIGHT // 2 - 70))
        screen.blit(home, (WIDTH // 2 - 100, HEIGHT // 2 + 5))
        screen.blit(play_again, (WIDTH // 2 + 40, HEIGHT // 2 + 5))

    # flip() the display to put the game on screen
    pygame.display.flip()
    clock.tick(60)  # limits FPS to 60

pygame.quit()
