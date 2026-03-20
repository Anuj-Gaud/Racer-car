import pygame
import time
import random

# ---------------- Initialize Pygame ----------------
pygame.init()
pygame.mixer.init()

# ---------------- Colors ----------------
black = (0, 0, 0)
white = (255, 255, 255)
red   = (255, 0, 0)
green = (0, 200, 0)

# ---------------- Display Settings ----------------
display_width = 1000
display_height = 800
gameDisplay = pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption('Racer')


try:
    intro_backgound = pygame.image.load("introbg.png").convert()
    intro_backgound = pygame.transform.scale(intro_backgound, (display_width,display_height))
except:
    print("Error: 'racarbg.png' not found.")
    pygame.quit()
    quit()
    
# ---------------- Load  Sound setting Image ----------------
try:
    sound_setting_img = pygame.image.load("soundsettingimage.png").convert_alpha()
    sound_setting_img = pygame.transform.scale(sound_setting_img, (display_width, display_height))
except:
    print("Error: 'soundsettingimage.png' not found.")
    pygame.quit()
    quit()

# ---------------- Load setting Image ----------------
try:
    setting_img= pygame.image.load("setting.png").convert_alpha()
    setting_imgk = pygame.transform.scale(setting_img, (50, 50))
except:
    print("Error: 'setting.png' not found.")
    pygame.quit()
    quit()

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
    car_width, car_height = 90, 120
    carImg = pygame.transform.scale(carImg, (car_width, car_height))
except:
    print("Error: 'racar.png' not found.")
    pygame.quit()
    quit()

# ---------------- Load Enemy Car Image ----------------
try:
    enemyImg = [
        pygame.transform.scale(pygame.image.load('enemycar.png'), (90, 130)),
        pygame.transform.scale(pygame.image.load('enemycar1.png'), (90, 180)),
        pygame.transform.scale(pygame.image.load('enemycar2.png'), (90, 120)),
    ]
except Exception as e:
    print("Error loading one-way enemy images:", e)
    pygame.quit()
    quit()

try:
    enemyImg2 = [
        pygame.transform.scale(pygame.image.load('enemycar3.png'), (90, 180)),
        pygame.transform.scale(pygame.image.load('enemycar4.png'), (90, 120)),
        pygame.transform.scale(pygame.image.load('enemycar5.png'), (90, 130)),
    ]
except Exception as e:
    print("Error loading two-way enemy images:", e)
    pygame.quit()
    quit()
# ---------------- Load Enemy Car Image ----------------





# ---------------- Load Blast Image ----------------
try:

    blast = pygame.image.load('blast.png').convert_alpha()
    blast_width, blast_height = 120,120 
    blast = pygame.transform.scale(blast, (blast_width, blast_height))
    blast.set_alpha(300)  # fixed transparency
except:
    print("Error: 'blast.png' not found.")
    pygame.quit()
    quit()

# ----------------Setting details Mute Unmute ----------------
try:
    mute_img = pygame.image.load("mute.png").convert_alpha()
    mute_img = pygame.transform.scale(mute_img, (55, 55))
    unmute_img = pygame.image.load("unmute.png").convert_alpha()
    unmute_img = pygame.transform.scale(unmute_img, (55,55))
except:
    print("Error: 'mute.png' or 'unmute.png' not found.")
    pygame.quit()
    quit()
# ---------------- Load gamemap Image ----------------
try:
    gamemap_img=pygame.image.load("gamemap.png").convert_alpha()
    oneway_img=pygame.image.load("oneway.png").convert_alpha()
    twoway_img=pygame.image.load("twoway.png").convert_alpha()
    plainimg_img=pygame.image.load("plainimg.png").convert_alpha()
    gamemap_img=pygame.transform.scale(gamemap_img,(display_width,display_height))
    oneway_img=pygame.transform.scale(oneway_img,(display_width,display_height))
    twoway_img=pygame.transform.scale(twoway_img,(display_width,display_height))
    plainimg_img=pygame.transform.scale(plainimg_img,(display_width,display_height))
except:
    print("Error: 'gamemap.png' not found.")
    print("Error: 'oneway.png' not found.")
    print("Error: 'twoway.png' not found.")
    print("Error: 'plainimg.png' not found.")
    pygame.quit()
    quit()


# ---------------- Load Blast Image ----------------
try:
    loading_image= pygame.image.load('loading.jpg').convert_alpha()
    loading_image = pygame.transform.scale(loading_image, (display_width, display_height))
except:
    print("Error: 'loading.jpg' not found.")
    pygame.quit()
    quit()

# ---------------- Load Sound effect ----------------
try:
    crash_sound = pygame.mixer.Sound("crash.mp3")
    beep = pygame.mixer.Sound("beep.mp3")
    beep.set_volume(0.8)
    button_click = pygame.mixer.Sound("buttonclick.wav")
    pygame.mixer.music.load("bg.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

except:
    print("Error: 'crash.mp3' not found.")
    print("Error: 'beep.mp3' not found.")
    print("Error: 'buttonclick.wav' not found.")
    print("Error: 'bg.mp3' not found.")
    pygame.time.delay(2000)
    pygame.quit()
    quit()





# ---------------- Clock & FPS ----------------
clock = pygame.time.Clock()
FPS = 140

# ---------------- Drawing Functions ----------------
def draw_car(x, y):
    gameDisplay.blit(carImg, (x, y))


def setting_click():
    setting_rect = setting_img.get_rect()
    setting_rect.topleft = (display_width - 60, 10)
    mouse_pos = pygame.mouse.get_pos()
    if setting_rect.collidepoint(mouse_pos):
        if pygame.mouse.get_pressed()[0]:
            button_click.play()
            pygame.time.delay(200)
            sound_menu()

def sound_menu():
    running = True
    font = pygame.font.SysFont(None, 40)
    
    volume = pygame.mixer.music.get_volume()
    muted = volume == 0.0

    # Layout positions
    center_x = display_width // 2
    radio_y = 180
    radio_size = 70
    spacing = 40

    mute_radio_rect = pygame.Rect(center_x - radio_size - spacing, radio_y, radio_size, radio_size)
    unmute_radio_rect = pygame.Rect(center_x + spacing, radio_y, radio_size, radio_size)

    vol_up_button = pygame.Rect(center_x - 80, radio_y + radio_size + 40, 60, 60)
    vol_down_button = pygame.Rect(center_x + 20, radio_y + radio_size + 40, 60, 60)

    back_button = pygame.Rect(center_x - 70, display_height - 120, 140, 60)

    while running:
        gameDisplay.blit(sound_setting_img, (0, 0))

        # Title
        title_text = font.render("Sound Settings", True, white)
        gameDisplay.blit(title_text, (center_x - title_text.get_width() // 2, 25))

        # Draw radio buttons (highlight selected)
        pygame.draw.rect(gameDisplay, green if muted else white, mute_radio_rect, 4, border_radius=35)
        pygame.draw.rect(gameDisplay, green if not muted else white, unmute_radio_rect, 4, border_radius=35)
        gameDisplay.blit(mute_img, mute_img.get_rect(center=mute_radio_rect.center))
        gameDisplay.blit(unmute_img, unmute_img.get_rect(center=unmute_radio_rect.center))

        # Labels under radio buttons
        mute_label = font.render("Mute", True, white)
        unmute_label = font.render("Unmute", True, white)
        gameDisplay.blit(mute_label, (mute_radio_rect.centerx - mute_label.get_width() // 2, mute_radio_rect.bottom + 5))
        gameDisplay.blit(unmute_label, (unmute_radio_rect.centerx - unmute_label.get_width() // 2, unmute_radio_rect.bottom + 5))

        # Volume buttons
        pygame.draw.rect(gameDisplay, green, vol_up_button, border_radius=30)
        pygame.draw.rect(gameDisplay, green, vol_down_button, border_radius=30)
        up_text = font.render("+", True, black)
        down_text = font.render("-", True, black)
        gameDisplay.blit(up_text, (vol_up_button.centerx - up_text.get_width() // 2, vol_up_button.centery - up_text.get_height() // 2))
        gameDisplay.blit(down_text, (vol_down_button.centerx - down_text.get_width() // 2, vol_down_button.centery - down_text.get_height() // 2))

        # Volume display
        vol_display = font.render(f"Volume: {int(volume * 100)}%", True, white)
        gameDisplay.blit(vol_display, (center_x - vol_display.get_width() // 2, vol_up_button.bottom + 20))

        # Back button
        pygame.draw.rect(gameDisplay, red, back_button, border_radius=30)
        back_text = font.render("Back", True, white)
        gameDisplay.blit(back_text, (back_button.centerx - back_text.get_width() // 2, back_button.centery - back_text.get_height() // 2))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if mute_radio_rect.collidepoint(mouse_pos):
                    muted = True
                    volume = 0.0
                    pygame.mixer.music.set_volume(volume)
                    beep.set_volume(volume)
                    crash_sound.set_volume(volume)
                    button_click.play()
                    pygame.time.delay(200)
                elif unmute_radio_rect.collidepoint(mouse_pos):
                    muted = False
                    volume = 0.5
                    pygame.mixer.music.set_volume(volume)
                    beep.set_volume(volume)
                    crash_sound.set_volume(volume)
                    button_click.play()
                    pygame.time.delay(200)
                elif vol_up_button.collidepoint(mouse_pos):
                    volume = min(1.0, volume + 0.1)
                    pygame.mixer.music.set_volume(volume)
                    beep.set_volume(volume)
                    crash_sound.set_volume(volume)
                    muted = volume == 0.0
                    button_click.play()
                    pygame.time.delay(200)
                elif vol_down_button.collidepoint(mouse_pos):
                    volume = max(0.0, volume - 0.1)
                    pygame.mixer.music.set_volume(volume)
                    beep.set_volume(volume)
                    crash_sound.set_volume(volume)
                    muted = volume == 0.0
                    button_click.play()
                    pygame.time.delay(200)
                elif back_button.collidepoint(mouse_pos):
                    button_click.play()
                    pygame.time.delay(200)
                    running = False


def show_speed(speed):
    font = pygame.font.SysFont(None, 30)
    text = font.render(f"Speed: {int(speed)} km/h", True, white)
    gameDisplay.blit(text, (350, 750))

def show_blast(x, y):
    blast_x = x - 10
    blast_y = y - 10
    gameDisplay.blit(blast, (blast_x, blast_y))
    pygame.display.update()
    pygame.time.delay(1000)


def loading_screen():
    gameDisplay.blit(loading_image, (0, 0))
    pygame.display.update()
    pygame.time.delay(3000)


def danger_dodged(count):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Score: " + str(count), True, red)
    gameDisplay.blit(text, (10, 10))

def text_objects(text, font, color):
    text_surface = font.render(text, True, color)
    return text_surface, text_surface.get_rect()

def mapscreen():
    selecting = True
    selected_mode = None

    while selecting:
        gameDisplay.blit(gamemap_img, (0, 0))



        font = pygame.font.SysFont(None, 40)
        center_x = display_width // 2
        back_button = pygame.Rect(center_x - 70, display_height - 120, 140, 60)
        # Back button
        pygame.draw.rect(gameDisplay, red, back_button, border_radius=30)
        back_text = font.render("Back", True, white)
        gameDisplay.blit(back_text, (back_button.centerx - back_text.get_width() // 2, back_button.centery - back_text.get_height() // 2))
        
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()    
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if back_button.collidepoint(mouse_pos):
                    button_click.play()
                    pygame.time.delay(200)
                    game_intro()
                    
                    selecting = False
        
        # Draw panel
        panel_rect = pygame.Rect(150, 200, 500, 300)
        panel = pygame.Surface((panel_rect.width, panel_rect.height), pygame.SRCALPHA)
        panel.fill((20, 40, 80, 180))
        gameDisplay.blit(panel, panel_rect.topleft)

        # Draw plain image preview
        plainimg_rect = pygame.Rect(175, 225, 450, 280)
        plainimg_scaled = pygame.transform.scale(plainimg_img, (plainimg_rect.width, plainimg_rect.height))
        gameDisplay.blit(plainimg_scaled, plainimg_rect.topleft)


        # Draw ONE-WAY button
        oneway_rect = pygame.Rect(690, 260, 200, 70)
        oneway_scaled = pygame.transform.scale(oneway_img, (oneway_rect.width, oneway_rect.height))
        gameDisplay.blit(oneway_scaled, oneway_rect.topleft)

        # Draw TWO-WAY button
        twoway_rect = pygame.Rect(690, 360, 200, 70)
        twoway_scaled = pygame.transform.scale(twoway_img, (twoway_rect.width, twoway_rect.height))
        gameDisplay.blit(twoway_scaled, twoway_rect.topleft)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if oneway_rect.collidepoint(mouse_pos):
                    selected_mode = "oneway"
                    button_click.play()
                    pygame.time.delay(200)

                    game_loop()
                
                    selecting = False
                elif twoway_rect.collidepoint(mouse_pos):
                    selected_mode = "twoway"
                    button_click.play()
                    pygame.time.delay(200)

                    twoway()
                    selecting = False

    # After selection, start the game loop 

    




def game_intro():
    intro = True

    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        gameDisplay.blit(intro_backgound, (0, 0))
        gameDisplay.blit(setting_imgk, (display_width - 60, 10))


        setting_click()
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        blink = pygame.time.get_ticks() // 600 
        if blink % 2 == 0: 
            text_surf, text_rect = text_objects("TAP TO CONTINUE!", large_text,white)
            text_rect.center = (display_width / 2, display_height / 2 - 50)
            gameDisplay.blit(text_surf, text_rect)
        start_button = pygame.Rect(display_width / 2 - 100, display_height / 2 + 100, 100, 60)
        quit_button = pygame.Rect(display_width / 2 + 100, display_height / 2 + 100, 100, 60)
        mouse_pos = pygame.mouse.get_pos()

        if start_button.collidepoint(mouse_pos) or quit_button.collidepoint(mouse_pos):
            if pygame.mouse.get_pressed()[0]:
                button_click.play()
                pygame.time.delay(200)
                if start_button.collidepoint(mouse_pos):
                    intro = False
                    mapscreen()
                elif quit_button.collidepoint(mouse_pos):
                    pygame.quit()
                    quit()

        start_color = (0, 255, 0) if start_button.collidepoint(mouse_pos) else (0, 200, 0)
        quit_color = (255, 0, 0) if quit_button.collidepoint(mouse_pos) else (200, 0, 0)

        pygame.draw.rect(gameDisplay, start_color, start_button, border_radius=30)
        pygame.draw.rect(gameDisplay, quit_color, quit_button, border_radius=30)

        small_font = pygame.font.SysFont(None, 35)
        start_text, start_rect = text_objects("PLAY", small_font, black)
        quit_text, quit_rect = text_objects("EXIT", small_font, black)

        start_rect.center = start_button.center
        quit_rect.center = quit_button.center

        gameDisplay.blit(start_text, start_rect)
        gameDisplay.blit(quit_text, quit_rect)

        pygame.display.update()
        clock.tick(60)





# ---------------- Pause Menu ----------------
def pause_menu():
    paused = True
    button_click.play()
    pygame.time.delay(200)

    while paused:
        gameDisplay.blit(background, (0, 0))
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Paused", large_text, red)
        text_rect.center = (display_width / 2, display_height / 2 - 50)
        gameDisplay.blit(text_surf, text_rect)

        resume_button = pygame.Rect(display_width / 2 - 110, display_height / 2 + 20, 100, 50)
        quit_button = pygame.Rect(display_width / 2 + 10, display_height / 2 + 20, 100, 50)

        mouse_pos = pygame.mouse.get_pos()
        
        
        
        # Change color on hover
        resume_color = (0, 255, 0) if resume_button.collidepoint(mouse_pos) else (0, 200, 0)
        quit_color = (255, 0, 0) if quit_button.collidepoint(mouse_pos) else (200, 0, 0)

        pygame.draw.rect(gameDisplay, resume_color, resume_button,border_radius=20)
        pygame.draw.rect(gameDisplay, quit_color, quit_button,border_radius=20)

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
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                paused = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if resume_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    pygame.time.delay(200)
                    
                    countdown(gameDisplay)  # Show countdown before palying
                    game_loop()
                    paused = False
                elif quit_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    pygame.time.delay(200)
                    game_intro()
def pause_menu2():
    paused = True
    button_click.play()
    pygame.time.delay(200)

    while paused:
        gameDisplay.blit(background, (0, 0))
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Paused", large_text, red)
        text_rect.center = (display_width / 2, display_height / 2 - 50)
        gameDisplay.blit(text_surf, text_rect)

        resume_button = pygame.Rect(display_width / 2 - 110, display_height / 2 + 20, 100, 50)
        quit_button = pygame.Rect(display_width / 2 + 10, display_height / 2 + 20, 100, 50)

        mouse_pos = pygame.mouse.get_pos()
        
        
        
        # Change color on hover
        resume_color = (0, 255, 0) if resume_button.collidepoint(mouse_pos) else (0, 200, 0)
        quit_color = (255, 0, 0) if quit_button.collidepoint(mouse_pos) else (200, 0, 0)

        pygame.draw.rect(gameDisplay, resume_color, resume_button,border_radius=20)
        pygame.draw.rect(gameDisplay, quit_color, quit_button,border_radius=20)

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
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                paused = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if resume_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    pygame.time.delay(200)
                    
                    countdown(gameDisplay)  # Show countdown before palying
                    twoway()
                    paused = False
                elif quit_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    pygame.time.delay(200)
                    game_intro()

# ---------------- Crash Menu ----------------
def crash_menu():
    menu_running = True
    while menu_running:
        gameDisplay.blit(background, (0, 0))
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Game Over!", large_text, white)
        text_rect.center = (display_width / 2, display_height / 2 - 50)
        gameDisplay.blit(text_surf, text_rect)

        resume_button = pygame.Rect(display_width / 2 - 110, display_height / 2 + 20, 100, 50)
        quit_button = pygame.Rect(display_width / 2 + 10, display_height / 2 + 20, 100, 50)

        mouse_pos = pygame.mouse.get_pos()

        resume_color = (0, 255, 0) if resume_button.collidepoint(mouse_pos) else (0, 200, 0)
        quit_color = (255, 0, 0) if quit_button.collidepoint(mouse_pos) else (200, 0, 0)

        pygame.draw.rect(gameDisplay, resume_color, resume_button,border_radius=20)
        pygame.draw.rect(gameDisplay, quit_color, quit_button,border_radius=20)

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
                if resume_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    menu_running = False
                    game_loop()  # Resume the game
                    return
                elif quit_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    pygame.time.delay(200)
                    game_intro()
def crash_menu2():
    menu_running = True
    while menu_running:
        gameDisplay.blit(background, (0, 0))
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Game Over!", large_text, white)
        text_rect.center = (display_width / 2, display_height / 2 - 50)
        gameDisplay.blit(text_surf, text_rect)

        resume_button = pygame.Rect(display_width / 2 - 110, display_height / 2 + 20, 100, 50)
        quit_button = pygame.Rect(display_width / 2 + 10, display_height / 2 + 20, 100, 50)

        mouse_pos = pygame.mouse.get_pos()

        resume_color = (0, 255, 0) if resume_button.collidepoint(mouse_pos) else (0, 200, 0)
        quit_color = (255, 0, 0) if quit_button.collidepoint(mouse_pos) else (200, 0, 0)

        pygame.draw.rect(gameDisplay, resume_color, resume_button,border_radius=20)
        pygame.draw.rect(gameDisplay, quit_color, quit_button,border_radius=20)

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
                if resume_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    menu_running = False
                    twoway()  # Resume the game
                    
                elif quit_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play()
                    pygame.time.delay(200)
                    game_intro()



# ---------------- Enemy Car Class1 ----------------
class EnemyCar1:
    def __init__(self, lane):
        self.x = lane
        self.y = -random.randint(150, 900)
        self.speed = random.randint(7, 8)
        self.image = random.choice(enemyImg)
        

    def move(self):
        self.y += self.speed
        self.speed += 0.001  # Gradually increase speed

    def draw(self):
        gameDisplay.blit(self.image, (self.x, self.y))

    def off_screen(self):
        return self.y > display_height

    def rect(self):
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())



# ---------------- Enemy Car Class2 ----------------

class EnemyCar2:
    def __init__(self, lane):
        self.x = lane
        self.speed = random.randint(7, 8)
        self.image = random.choice(enemyImg2)
        if lane in [220, 350]:  # lanes 1 and 2: downwards
            self.direction = 1
            self.y = -random.randint(50, 200)
            self.flipped = False
        else:                   # lanes 3 and 4: upwards
            self.direction = 1
            self.y = -random.randint(50, 200)
            self.flipped = True

    def move(self):
        self.y += self.speed * self.direction
        self.speed += 0.001

    def draw(self):
        if self.flipped:
            flipped_img = pygame.transform.flip(self.image, False, True)
            gameDisplay.blit(flipped_img, (self.x, self.y))
        else:
            gameDisplay.blit(self.image, (self.x, self.y))

    def off_screen(self):
        return self.y > display_height

    def rect(self):
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())


# ---------------- Game Loop ----------------
def countdown(screen):
    font = pygame.font.Font(None, 100)

    for count in ["READY","SET","GO!"]:
        if beep:
            beep.play()

        for alpha in range(0, 256, 10):
            screen.blit(background,(0,0))

            text = font.render(count, True, red)
            text.set_alpha(alpha)

            text_surface = pygame.Surface(text.get_size(), pygame.SRCALPHA)
            text_surface.blit(text, (0, 0))

            text_rect = text.get_rect(center=(display_width // 2, display_height // 2))
            screen.blit(text_surface, text_rect)


            pygame.display.update()
            pygame.time.delay(30)

        pygame.time.delay(200)


     
def twoway():


    x = (display_width - car_width) // 1.7
    y = display_height * 0.8
    x_change = 0
    y_change = 0

    road_left = 100
    road_right = 900

    enemies = []
    spawn_delay = 0
    dodged = 0

    background_1 = 0
    background_2 = -display_height
    background_speed = 5

    pause_x = display_width - 60
    pause_y = 10
    pause_width = 10
    pause_height = 30
    gap = 15
    pause_button_rect = pygame.Rect(pause_x, pause_y, pause_width * 2 + gap, pause_height)

    game_running = True

    countdown(gameDisplay)

    pygame.display.update()


    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                y_change -= 0.2
                if event.key == pygame.K_LEFT:
                    x_change = -5
                elif event.key == pygame.K_RIGHT:
                    x_change = 5
                elif event.key == pygame.K_p:
                    pause_menu2()

            if event.type == pygame.KEYUP:
                y_change += 0.2
                if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    
                    x_change = 0

            if event.type == pygame.MOUSEBUTTONDOWN:
                if pause_button_rect.collidepoint(pygame.mouse.get_pos()):
                    pause_menu2()

        background_speed += 0.001  # Gradually increase speed
        
        background_1 += background_speed
        background_2 += background_speed

        if background_1 >= display_height:
            background_1 = -display_height
        if background_2 >= display_height:
            background_2 = -display_height

        gameDisplay.blit(background, (0, background_1))
        gameDisplay.blit(background, (0, background_2))

        x += x_change

        # Spawn enemies without overlapping x positions

        spawn_delay += 1
        if spawn_delay > 30 and len(enemies) < 3:
            used_lanes = [enemy.x for enemy in enemies]
            available_lanes = [lane for lane in [220, 350, 550, 700] if lane not in used_lanes]
            if available_lanes:
                lane = random.choice(available_lanes)
                enemy = EnemyCar2(lane)
                enemies.append(enemy)
                spawn_delay = 0

        # Update enemies
        for enemy in enemies[:]:
            enemy.move()
            enemy.draw()
            if enemy.off_screen():
                enemies.remove(enemy)
                dodged += 1

        draw_car(x, y)
        danger_dodged(dodged)
        show_speed(background_speed  * 10)

        # Draw pause button
        pygame.draw.rect(gameDisplay, red, (pause_x, pause_y, pause_width, pause_height))
        pygame.draw.rect(gameDisplay, red, (pause_x + pause_width + gap, pause_y, pause_width, pause_height))

        # Boundary check
        if x < road_left:
            x = road_left
            crash_sound.play()
            show_blast(x, y)
            crash_menu2()
            return
        elif x > road_right - car_width:
            x = road_right - car_width
            crash_sound.play()
            show_blast(x, y)
            crash_menu2()
            return

        # Collision check
        car_rect = pygame.Rect(x, y, car_width, car_height)
        for enemy in enemies:
            if car_rect.colliderect(enemy.rect()):
                crash_sound.play()
                show_blast(x, y)
                crash_menu2()
                return

        pygame.display.update()
        clock.tick(FPS)     


def game_loop():
    x = (display_width - car_width) // 1.7
    y = display_height * 0.8
    x_change = 0
    y_change = 0

    road_left = 100
    road_right = 900

    enemies = []
    spawn_delay = 0
    dodged = 0

    background_1 = 0
    background_2 = -display_height
    background_speed = 5

    pause_x = display_width - 60
    pause_y = 10
    pause_width = 10
    pause_height = 30
    gap = 15
    pause_button_rect = pygame.Rect(pause_x, pause_y, pause_width * 2 + gap, pause_height)

    game_running = True

    countdown(gameDisplay)

    pygame.display.update()


    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                y_change -= 0.2
                if event.key == pygame.K_LEFT:
                    x_change = -5
                elif event.key == pygame.K_RIGHT:
                    x_change = 5
                elif event.key == pygame.K_p:
                    pause_menu()

            if event.type == pygame.KEYUP:
                y_change += 0.2
                if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    
                    x_change = 0

            if event.type == pygame.MOUSEBUTTONDOWN:
                if pause_button_rect.collidepoint(pygame.mouse.get_pos()):
                    pause_menu()

        background_speed += 0.001  # Gradually increase speed
        
        background_1 += background_speed
        background_2 += background_speed

        if background_1 >= display_height:
            background_1 = -display_height
        if background_2 >= display_height:
            background_2 = -display_height

        gameDisplay.blit(background, (0, background_1))
        gameDisplay.blit(background, (0, background_2))

        x += x_change

        # Spawn enemies without overlapping x positions

        spawn_delay += 1
        if spawn_delay > 30 and len(enemies) < 3:
            used_lanes = [enemy.x for enemy in enemies]
            available_lanes = [lane for lane in [220, 350, 550, 700] if lane not in used_lanes]
            if available_lanes:
                lane = random.choice(available_lanes)
                enemy = EnemyCar1(lane)
                enemies.append(enemy)
                spawn_delay = 0

        # Update enemies
        for enemy in enemies[:]:
            enemy.move()
            enemy.draw()
            if enemy.off_screen():
                enemies.remove(enemy)
                dodged += 1

        draw_car(x, y)
        danger_dodged(dodged)
        show_speed(background_speed  * 10)

        # Draw pause button
        pygame.draw.rect(gameDisplay, red, (pause_x, pause_y, pause_width, pause_height))
        pygame.draw.rect(gameDisplay, red, (pause_x + pause_width + gap, pause_y, pause_width, pause_height))

        # Boundary check
        if x < road_left:
            x = road_left
            crash_sound.play()
            show_blast(x, y)
            crash_menu()
            return
        elif x > road_right - car_width:
            x = road_right - car_width
            crash_sound.play()
            show_blast(x, y)
            crash_menu()
            return

        # Collision check
        car_rect = pygame.Rect(x, y, car_width, car_height)
        for enemy in enemies:
            if car_rect.colliderect(enemy.rect()):
                crash_sound.play()
                show_blast(x, y)
                crash_menu()
                return

        pygame.display.update()
        clock.tick(FPS)

# ---------------- Main Loop ----------------
loading_screen()
game_intro()

