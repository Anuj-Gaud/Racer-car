import pygame
import time
import random
import tkinter as tk
from tkinter import messagebox
# Initialize Pygame
pygame.init()

# Display settings
display_width = 800
display_height = 600

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN=(0,25,0)
GRAY=(180,180,180)

# Game display and clock
gameDisplay= pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption('Racer')
clock = pygame.time.Clock()
font=pygame.font.SysFont(None, 40)
# Car image
carImg = pygame.image.load('racer.png')
car_width, car_height = 150, 100
carImg = pygame.transform.scale(carImg, (car_width, car_height))

# Draw obstacle
def danger(dangerx, dangery, dangerw, dangerh, color):
    pygame.draw.rect(gameDisplay, color, [dangerx, dangery, dangerw, dangerh])

# Draw car
def car(x, y):H
    gameDisplay.blit(carImg, (x, y))

# Display dodged count
def danger_dodged(count):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Dodged: " + str(count), True, BLACK)
    gameDisplay.blit(text, (0, 0))

# Text rendering utility
def text_objects(text, font, color):
    textsurface = font.render(text, True, color)
    return textsurface, textsurface.get_rect()

# Show message and wait
def message_display(text):
    largeText = pygame.font.Font('freesansbold.ttf', 50)
    TextSurf, TextRect = text_objects(text, largeText, RED)
    TextRect.center = ((display_width / 2), (display_height / 2))
    gameDisplay.blit(TextSurf, TextRect)
    pygame.display.update()
    wait_for_restart()

# Wait for user to restart or quit
def wait_for_restart():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_loop()
                    return
                elif event.key == pygame.K_q:
                    pygame.quit()
                    quit()

# On crash
def crash():
    message_display("CRASHED! Press R to Restart or Q to Quit")

# Main game loop
def game_loop():
    x = (display_width * 0.45)
    y = (display_height * 0.8)
    x_change = 0

    danger_startx = random.randrange(0, display_width - 50)
    danger_starty = -600
    danger_speed = 7
    danger_width = 50
    danger_height = 50
    dodged = 0

    gameExit = False
def draw_confirmation_box():
    box_rect = pygame.Rect(200, 200, 400, 200)
    pygame.draw.rect(gameDisplay, GRAY, box_rect)
    pygame.draw.rect(gameDisplay, BLACK, box_rect, 4)

    # Text
    text = font.render("Do you want to resume or quit?", True, BLACK)
    gameDisplay.blit(text, (box_rect.x + 30, box_rect.y + 40))

    # Buttons
    resume_button = pygame.Rect(220, 300, 150, 50)
    quit_button = pygame.Rect(430, 300, 150, 50)

    pygame.draw.rect(gameDisplay, GREEN, resume_button)
    pygame.draw.rect(gameDisplay, RED, quit_button)

    resume_text = font.render("Resume", True, BLACK)
    quit_text = font.render("Quit", True, BLACK)

    gameDisplay.blit(resume_text, (resume_button.x + 30, resume_button.y + 10))
    gameDisplay.blit(quit_text, (quit_button.x + 45, quit_button.y + 10))

    return resume_button, quit_button

# Game loop
paused = True
running = True

while running:
    gameDisplay.fill(WHITE)

    if paused:
        resume_btn, quit_btn = draw_confirmation_box()
    else:
        game_text = font.render("Game Running... Press P to pause", True, BLACK)
        gameDisplay.blit(game_text, (200, 280))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if paused and event.type == pygame.MOUSEBUTTONDOWN:
            if resume_btn.collidepoint(event.pos):
                paused = False
            elif quit_btn.collidepoint(event.pos):
                pygame.quit()
                sys.exit()

        if not paused and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                paused = True    

    while not gameExit:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -5
                if event.key == pygame.K_RIGHT:
                    x_change = 5

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    x_change = 0

        x += x_change

        gameDisplay.fill(white)
        danger(danger_startx, danger_starty, danger_width, danger_height, red)
        danger_starty += danger_speed
        car(x, y)
        danger_dodged(dodged)

        # Check bounds
        if x > display_width - car_width or x < 0:
            crash()

        # Respawn obstacle
        if danger_starty > display_height:
            danger_starty = 0 - danger_height
            danger_startx = random.randrange(0, display_width - danger_width)
            dodged += 1
            danger_speed += 0.5

        # Collision detection
        if y < danger_starty + danger_height and y + car_height > danger_starty:
            if x < danger_startx + danger_width and x + car_width > danger_startx:
                crash()

        pygame.display.update()
        clock.tick(60)


# Start game
game_loop()
pygame.quit()
quit()
