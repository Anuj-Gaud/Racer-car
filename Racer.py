import pygame
import time
import random

# ---------------- Initialize Pygame ----------------
pygame.init()

# ---------------- Colors ----------------
black = (0, 0, 0)
white = (255, 255, 255)
red   = (255, 0, 0)
green = (0, 200, 0)

# ---------------- Display Settings ----------------
display_width = 800
display_height = 600
gameDisplay = pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption('Racer')

# ---------------- Load Background ----------------
try:
    background = pygame.image.load("racarbg.jpg").convert()
    background = pygame.transform.scale(background, (display_width, display_height))
except:
    print("Error: 'racarbg.jpg' not found.")
    pygame.quit()
    quit()

# ---------------- Load Car Image ----------------
try:
    carImg = pygame.image.load('racar.png')
    car_width, car_height = 80, 110
    carImg = pygame.transform.scale(carImg, (car_width, car_height))
except:
    print("Error: 'racar.png' not found.")
    pygame.quit()
    quit()

# ---------------- Load Enemy Car Image ----------------
try:
    enemyImg = pygame.image.load('enemycar.png')
    enemy_width, enemy_height = 80, 110
    enemyImg = pygame.transform.scale(enemyImg, (enemy_width, enemy_height))
except:
    print("Error: 'enemycar.png' not found.")
    pygame.quit()
    quit()

# ---------------- Load Blast Image ----------------
try:
    blast = pygame.image.load('blast.png').convert_alpha()
    blast_width, blast_height = 100, 100
    blast = pygame.transform.scale(blast, (blast_width, blast_height))
    blast.set_alpha(500)  # Set transparency
except:
    print("Error: 'blast.jpg' not found.")
    pygame.quit()
    quit()

# ---------------- Clock & FPS ----------------
clock = pygame.time.Clock()
FPS = 90

# ---------------- Drawing Functions ----------------
def draw_car(x, y):
    gameDisplay.blit(carImg, (x, y))

def draw_enemy(x, y):
    gameDisplay.blit(enemyImg, (x, y))

def show_blast(x, y):
    blast_x = x - 10
    blast_y = y - 10
    gameDisplay.blit(blast, (blast_x, blast_y))
    pygame.display.update()
    pygame.time.delay(1000)  # Show blast for 1 second

def danger_dodged(count):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Score: " + str(count), True, red)
    gameDisplay.blit(text, (10, 10))

def text_objects(text, font, color):
    text_surface = font.render(text, True, color)
    return text_surface, text_surface.get_rect()

# ---------------- Pause Menu ----------------
def pause_menu():
    paused = True
    while paused:
        gameDisplay.blit(background, (0, 0))

        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Paused", large_text, red)
        text_rect.center = (display_width / 2, display_height / 2 - 50)
        gameDisplay.blit(text_surf, text_rect)

        resume_button = pygame.Rect(display_width / 2 - 110, display_height / 2 + 20, 100, 50)
        quit_button   = pygame.Rect(display_width / 2 + 10, display_height / 2 + 20, 100, 50)

        pygame.draw.rect(gameDisplay, green, resume_button)
        pygame.draw.rect(gameDisplay, red, quit_button)

        small_font = pygame.font.SysFont(None, 35)
        resume_text, resume_rect = text_objects("Resume", small_font, black)
        quit_text, quit_rect = text_objects("Quit", small_font, black)

        resume_rect.center = resume_button.center
        quit_rect.center = quit_button.center

        gameDisplay.blit(resume_text, resume_rect)
        gameDisplay.blit(quit_text, quit_rect)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if resume_button.collidepoint(mouse_pos):
                    paused = False
                elif quit_button.collidepoint(mouse_pos):
                    pygame.quit()
                    quit()

# ---------------- Crash Menu ----------------
def crash_menu():
    menu_running = True
    while menu_running:
        gameDisplay.blit(background, (0, 0))

        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("You Crashed!", large_text, red)
        text_rect.center = (display_width / 2, display_height / 2 - 50)
        gameDisplay.blit(text_surf, text_rect)

        resume_button = pygame.Rect(display_width / 2 - 110, display_height / 2 + 20, 100, 50)
        quit_button   = pygame.Rect(display_width / 2 + 10, display_height / 2 + 20, 100, 50)

        pygame.draw.rect(gameDisplay, green, resume_button)
        pygame.draw.rect(gameDisplay, red, quit_button)

        small_font = pygame.font.SysFont(None, 35)
        resume_text, resume_rect = text_objects("Resume", small_font, black)
        quit_text, quit_rect = text_objects("Quit", small_font, black)

        resume_rect.center = resume_button.center
        quit_rect.center = quit_button.center

        gameDisplay.blit(resume_text, resume_rect)
        gameDisplay.blit(quit_text, quit_rect)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if resume_button.collidepoint(mouse_pos):
                    menu_running = False
                elif quit_button.collidepoint(mouse_pos):
                    pygame.quit()
                    quit()

# ---------------- Game Loop ----------------
def game_loop():
    x = (display_width - car_width) // 1.7
    y = display_height * 0.8
    x_change = 0

    road_left = 100
    road_right = 700

    enemy_x = random.randrange(road_left, road_right - enemy_width)
    enemy_y = -600
    enemy_speed = 5

    dodged = 0

    background_1 = 0
    background_2 = -display_height
    background_speed = 7

    game_running = True

    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -5
                elif event.key == pygame.K_RIGHT:
                    x_change = 5
                elif event.key == pygame.K_p:
                    pause_menu()

            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    x_change = 0

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if pause_button_rect.collidepoint(mouse_pos):
                    pause_menu()

        background_1 += background_speed
        background_2 += background_speed

        if background_1 >= display_height:
            background_1 = -display_height
        if background_2 >= display_height:
            background_2 = -display_height

        gameDisplay.blit(background, (0, background_1))
        gameDisplay.blit(background, (0, background_2))

        x += x_change

        draw_enemy(enemy_x, enemy_y)
        enemy_y += enemy_speed

        draw_car(x, y)
        danger_dodged(dodged)

        # Draw Pause Button
        pause_x = display_width - 60
        pause_y = 10
        pause_width = 10
        pause_height = 30
        gap = 15
        pause_button_rect = pygame.Rect(pause_x, pause_y, pause_width * 2 + gap, pause_height)

        pygame.draw.rect(gameDisplay, black, (pause_x, pause_y, pause_width, pause_height))
        pygame.draw.rect(gameDisplay, black, (pause_x + pause_width + gap, pause_y, pause_width, pause_height))

        # Boundary Check
        if x < road_left:
            x = road_left
            crash_menu()
            return
        elif x > road_right - car_width:
            x = road_right - car_width
            crash_menu()
            return

        # Enemy Reset
        if enemy_y > display_height:
            enemy_y = -enemy_height
            enemy_x = random.randrange(road_left, road_right - enemy_width)
            dodged += 1
            enemy_speed += 0.2

        car_rect = pygame.Rect(x, y, car_width, car_height)
        enemy_rect = pygame.Rect(enemy_x, enemy_y, enemy_width, enemy_height)

        if car_rect.colliderect(enemy_rect):
            show_blast(x, y)
            crash_menu()
            return

        pygame.display.update()
        clock.tick(FPS)

# ---------------- Main Loop ----------------
while True:
    game_loop()
