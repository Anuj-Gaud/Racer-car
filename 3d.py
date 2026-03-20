import pygame, sys, math, random, time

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

# ---------------- Load Images (your originals) ----------------
def must_load(path, convert_alpha=False, scale=None, fail_name=None):
    try:
        img = pygame.image.load(path)
        img = img.convert_alpha() if convert_alpha else img.convert()
        if scale:
            img = pygame.transform.scale(img, scale)
        return img
    except Exception as e:
        print(f"Error: '{fail_name or path}' not found or failed to load:", e)
        pygame.quit(); sys.exit()

intro_backgound = must_load("introbg.png", convert_alpha=False,
                            scale=(display_width, display_height), fail_name="introbg.png")

sound_setting_img = must_load("soundsettingimage.png", convert_alpha=True,
                              scale=(display_width, display_height), fail_name="soundsettingimage.png")

setting_img = must_load("setting.png", convert_alpha=True, fail_name="setting.png")
setting_imgk = pygame.transform.scale(setting_img, (50, 50))

background = must_load("racarbg.jpg", convert_alpha=False,
                       scale=(display_width, display_height), fail_name="racarbg.jpg")

# Player car
carImg_raw = must_load('racar.png', convert_alpha=True, fail_name="racar.png")
car_width, car_height = 90, 120
carImg = pygame.transform.scale(carImg_raw, (car_width, car_height))

# Enemies (we will rescale per distance; keep originals high-ish res)
enemyImg = [
    must_load('enemycar.png',  convert_alpha=True, fail_name="enemycar.png"),
    must_load('enemycar1.png', convert_alpha=True, fail_name="enemycar1.png"),
    must_load('enemycar2.png', convert_alpha=True, fail_name="enemycar2.png"),
]
enemyImg2 = [
    must_load('enemycar3.png', convert_alpha=True, fail_name="enemycar3.png"),
    must_load('enemycar4.png', convert_alpha=True, fail_name="enemycar4.png"),
    must_load('enemycar5.png', convert_alpha=True, fail_name="enemycar5.png"),
]

blast_raw = must_load('blast.png', convert_alpha=True, fail_name="blast.png")
blast_width, blast_height = 120, 120
blast = pygame.transform.scale(blast_raw, (blast_width, blast_height))
blast.set_alpha(255)

mute_img   = must_load("mute.png",   convert_alpha=True, scale=(55,55), fail_name="mute.png")
unmute_img = must_load("unmute.png", convert_alpha=True, scale=(55,55), fail_name="unmute.png")

gamemap_img = must_load("gamemap.png", convert_alpha=True,
                        scale=(display_width,display_height), fail_name="gamemap.png")
oneway_img  = must_load("oneway.png", convert_alpha=True,
                        scale=(display_width,display_height), fail_name="oneway.png")
twoway_img  = must_load("twoway.png", convert_alpha=True,
                        scale=(display_width,display_height), fail_name="twoway.png")
plainimg_img= must_load("plainimg.png", convert_alpha=True,
                        scale=(display_width,display_height), fail_name="plainimg.png")

loading_image = must_load('loading.jpg', convert_alpha=False,
                          scale=(display_width, display_height), fail_name="loading.jpg")

# ---------------- Load Sounds ----------------
try:
    crash_sound = pygame.mixer.Sound("crash.mp3")
    beep = pygame.mixer.Sound("beep.mp3"); beep.set_volume(0.8)
    button_click = pygame.mixer.Sound("buttonclick.wav")
    pygame.mixer.music.load("bg.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)
except Exception as e:
    print("A sound failed to load:", e)
    pygame.time.delay(2000)
    pygame.quit(); sys.exit()

# ---------------- Clock & FPS ----------------
clock = pygame.time.Clock()
FPS = 60

# ======================================================================
#                         P S E U D O - 3 D   C O R E
# ======================================================================
# World units (independent of pixels)
SEGMENT_LENGTH = 200           # world Z units between segments
DRAW_DISTANCE  = 200           # how many segments ahead we draw
ROAD_WIDTH     = 2200          # full road world width
LANES          = 4
CAMERA_Y       = 1000          # camera height
FOV_DEG        = 60
CAMERA_DEPTH   = 1 / math.tan(math.radians(FOV_DEG/2))   # used for projection
HORIZON = int(display_height * 0.35)

# Player world state
PLAYER_Z_OFFSET = 1000   # how far ahead the player's car is from camera on Z (fixed)
PLAYER_MAX_X = (ROAD_WIDTH*0.5) - (ROAD_WIDTH/LANES)*0.55   # clamp inside road

def project(x, y, z, camera_x, camera_y, camera_z):
    """Project world (x,y,z) to screen (sx, sy) and scale. y=height above road."""
    dz = z - camera_z
    if dz <= 0.0001:
        dz = 0.0001  # avoid division by zero / behind camera
    scale = CAMERA_DEPTH / dz
    sx = int((1 + scale * (x - camera_x)) * display_width / 2)
    sy = int(HORIZON + scale * (-(y - camera_y)) * display_height/2)
    return sx, sy, scale

def track_curve_at(z):
    """Return lateral road offset (world X) for a simple sinusoidal curve."""
    return 600 * math.sin(z * 0.0008) + 300 * math.sin(z * 0.00021)

def draw_road(camera_x, camera_y, camera_z, speed):
    sky_color   = (135,206,235)
    grass_1     = (24,170,24)
    grass_2     = (16,140,16)
    road_color  = (50,50,50)
    rumble_1    = (240,240,240)
    rumble_2    = (210,0,0)
    lane_color  = (255,255,0)

    gameDisplay.fill(sky_color)

    base_curve = track_curve_at(camera_z)

    for n in range(DRAW_DISTANCE, 0, -1):
        # Current segment start/end Z
        z1 = camera_z + (n    ) * SEGMENT_LENGTH
        z2 = camera_z + (n - 1) * SEGMENT_LENGTH

        # Curve offset per segment (smooth)
        curve1 = track_curve_at(z1)
        curve2 = track_curve_at(z2)

        # Widths shrink with distance
        x1, y1, s1 = project(base_curve + curve1, 0, z1, camera_x, camera_y, camera_z)
        x2, y2, s2 = project(base_curve + curve2, 0, z2, camera_x, camera_y, camera_z)

        w1 = int(s1 * ROAD_WIDTH)
        w2 = int(s2 * ROAD_WIDTH)

        # Grass
        gcol = grass_1 if (n % 2 == 0) else grass_2
        pygame.draw.polygon(
    gameDisplay,
    gcol,
    [
        (0, int(y1)),
        (int(display_width), int(y1)),
        (int(display_width), int(y2)),
        (0, int(y2))
    ]
)


        # Rumble strips
        r1 = int(w1 * 1.15); r2 = int(w2 * 1.15)
        rcol = rumble_1 if (n % 2 == 0) else rumble_2
        pygame.draw.polygon(gameDisplay, rcol, [(x1-r1,y1),(x1+r1,y1),(x2+r2,y2),(x2-r2,y2)])

        # Road
        pygame.draw.polygon(gameDisplay, road_color, [(x1-w1,y1),(x1+w1,y1),(x2+w2,y2),(x2-w2,y2)])

        # Lane markers
        lane_w1 = w1 / LANES
        lane_w2 = w2 / LANES
        for l in range(1, LANES):
            lx1 = int(x1 - w1 + lane_w1*l)
            lx2 = int(x2 - w2 + lane_w2*l)
            if (n % 2) == 0:  # dashed
                pygame.draw.polygon(gameDisplay, lane_color,
                    [(lx1-2, y1), (lx1+2, y1), (lx2+2, y2), (lx2-2, y2)])

def world_lane_x(lane_index):
    lane_width = ROAD_WIDTH / LANES
    left_edge = -ROAD_WIDTH/2 + lane_width/2
    return left_edge + lane_width * lane_index

def draw_scaled_sprite(image, world_x, world_y, world_z, camera_x, camera_y, camera_z, anchor='center-bottom'):
    sx, sy, scale = project(world_x, world_y, world_z, camera_x, camera_y, camera_z)
    if scale <= 0: 
        return None, None
    w = max(1, int(image.get_width()  * scale))
    h = max(1, int(image.get_height() * scale))
    sprite = pygame.transform.smoothscale(image, (w, h))
    if anchor == 'center-bottom':
        screen_pos = (sx - w//2, sy - h)
    else:
        screen_pos = (sx, sy)
    gameDisplay.blit(sprite, screen_pos)
    return pygame.Rect(screen_pos[0], screen_pos[1], w, h), scale

# ======================================================================
#                         U I   H E L P E R S
# ======================================================================
def draw_car(x, y):
    gameDisplay.blit(carImg, (x, y))

def setting_click():
    setting_rect = setting_imgk.get_rect()
    setting_rect.topleft = (display_width - 60, 10)
    mouse_pos = pygame.mouse.get_pos()
    if setting_rect.collidepoint(mouse_pos):
        if pygame.mouse.get_pressed()[0]:
            button_click.play(); pygame.time.delay(200)
            sound_menu()

def sound_menu():
    running = True
    font = pygame.font.SysFont(None, 40)
    volume = pygame.mixer.music.get_volume()
    muted = volume == 0.0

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
        title_text = font.render("Sound Settings", True, white)
        gameDisplay.blit(title_text, (center_x - title_text.get_width() // 2, 25))

        pygame.draw.rect(gameDisplay, green if muted else white, mute_radio_rect, 4, border_radius=35)
        pygame.draw.rect(gameDisplay, green if not muted else white, unmute_radio_rect, 4, border_radius=35)
        gameDisplay.blit(mute_img, mute_img.get_rect(center=mute_radio_rect.center))
        gameDisplay.blit(unmute_img, unmute_img.get_rect(center=unmute_radio_rect.center))

        mute_label = font.render("Mute", True, white)
        unmute_label = font.render("Unmute", True, white)
        gameDisplay.blit(mute_label, (mute_radio_rect.centerx - mute_label.get_width() // 2, mute_radio_rect.bottom + 5))
        gameDisplay.blit(unmute_label, (unmute_radio_rect.centerx - unmute_label.get_width() // 2, unmute_radio_rect.bottom + 5))

        pygame.draw.rect(gameDisplay, green, vol_up_button, border_radius=30)
        pygame.draw.rect(gameDisplay, green, vol_down_button, border_radius=30)
        up_text = font.render("+", True, black)
        down_text = font.render("-", True, black)
        gameDisplay.blit(up_text, (vol_up_button.centerx - up_text.get_width() // 2, vol_up_button.centery - up_text.get_height() // 2))
        gameDisplay.blit(down_text, (vol_down_button.centerx - down_text.get_width() // 2, vol_down_button.centery - down_text.get_height() // 2))

        vol_display = font.render(f"Volume: {int(volume * 100)}%", True, white)
        gameDisplay.blit(vol_display, (center_x - vol_display.get_width() // 2, vol_up_button.bottom + 20))

        pygame.draw.rect(gameDisplay, red, back_button, border_radius=30)
        back_text = font.render("Back", True, white)
        gameDisplay.blit(back_text, (back_button.centerx - back_text.get_width() // 2, back_button.centery - back_text.get_height() // 2))

        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mp = pygame.mouse.get_pos()
                if mute_radio_rect.collidepoint(mp):
                    muted = True; volume = 0.0
                    pygame.mixer.music.set_volume(volume); beep.set_volume(volume); crash_sound.set_volume(volume)
                    button_click.play(); pygame.time.delay(200)
                elif unmute_radio_rect.collidepoint(mp):
                    muted = False; volume = 0.5
                    pygame.mixer.music.set_volume(volume); beep.set_volume(volume); crash_sound.set_volume(volume)
                    button_click.play(); pygame.time.delay(200)
                elif vol_up_button.collidepoint(mp):
                    volume = min(1.0, volume + 0.1)
                    pygame.mixer.music.set_volume(volume); beep.set_volume(volume); crash_sound.set_volume(volume)
                    muted = volume == 0.0; button_click.play(); pygame.time.delay(200)
                elif vol_down_button.collidepoint(mp):
                    volume = max(0.0, volume - 0.1)
                    pygame.mixer.music.set_volume(volume); beep.set_volume(volume); crash_sound.set_volume(volume)
                    muted = volume == 0.0; button_click.play(); pygame.time.delay(200)
                elif back_button.collidepoint(mp):
                    button_click.play(); pygame.time.delay(200)
                    running = False

def show_speed(speed_kmh):
    font = pygame.font.SysFont(None, 30)
    text = font.render(f"Speed: {int(speed_kmh)} km/h", True, white)
    gameDisplay.blit(text, (350, 750))

def show_blast(x, y):
    gameDisplay.blit(blast, (x-10, y-10))
    pygame.display.update()
    pygame.time.delay(800)

def loading_screen():
    gameDisplay.blit(loading_image, (0, 0))
    pygame.display.update()
    pygame.time.delay(1500)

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
    back_font = pygame.font.SysFont(None, 40)
    center_x = display_width // 2
    back_button = pygame.Rect(center_x - 70, display_height - 120, 140, 60)

    oneway_rect = pygame.Rect(690, 260, 200, 70)
    twoway_rect = pygame.Rect(690, 360, 200, 70)
    plainimg_rect = pygame.Rect(175, 225, 450, 280)

    while selecting:
        gameDisplay.blit(gamemap_img, (0, 0))
        pygame.draw.rect(gameDisplay, red, back_button, border_radius=30)
        back_text = back_font.render("Back", True, white)
        gameDisplay.blit(back_text, (back_button.centerx - back_text.get_width() // 2, back_button.centery - back_text.get_height() // 2))

        panel_rect = pygame.Rect(150, 200, 500, 300)
        panel = pygame.Surface((panel_rect.width, panel_rect.height), pygame.SRCALPHA)
        panel.fill((20, 40, 80, 180)); gameDisplay.blit(panel, panel_rect.topleft)
        gameDisplay.blit(pygame.transform.scale(plainimg_img, (plainimg_rect.width, plainimg_rect.height)), plainimg_rect.topleft)
        gameDisplay.blit(pygame.transform.scale(oneway_img, (oneway_rect.width, oneway_rect.height)), oneway_rect.topleft)
        gameDisplay.blit(pygame.transform.scale(twoway_img, (twoway_rect.width, twoway_rect.height)), twoway_rect.topleft)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mp = pygame.mouse.get_pos()
                if back_button.collidepoint(mp):
                    button_click.play(); pygame.time.delay(200)
                    game_intro(); selecting = False
                elif oneway_rect.collidepoint(mp):
                    selected_mode = "oneway"
                    button_click.play(); pygame.time.delay(200)
                    game_loop()
                    selecting = False
                elif twoway_rect.collidepoint(mp):
                    selected_mode = "twoway"
                    button_click.play(); pygame.time.delay(200)
                    twoway()
                    selecting = False

def game_intro():
    intro = True
    large_text = pygame.font.Font('freesansbold.ttf', 50)
    start_button = pygame.Rect(display_width/2 - 100, display_height/2 + 100, 100, 60)
    quit_button  = pygame.Rect(display_width/2 + 100, display_height/2 + 100, 100, 60)

    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

        gameDisplay.blit(intro_backgound, (0, 0))
        gameDisplay.blit(setting_imgk, (display_width - 60, 10))
        setting_click()

        blink = pygame.time.get_ticks() // 600
        if blink % 2 == 0:
            text_surf, text_rect = text_objects("TAP TO CONTINUE!", large_text, white)
            text_rect.center = (display_width / 2, display_height / 2 - 50)
            gameDisplay.blit(text_surf, text_rect)

        mp = pygame.mouse.get_pos()
        if start_button.collidepoint(mp) or quit_button.collidepoint(mp):
            if pygame.mouse.get_pressed()[0]:
                button_click.play(); pygame.time.delay(200)
                if start_button.collidepoint(mp):
                    intro = False; mapscreen()
                elif quit_button.collidepoint(mp):
                    pygame.quit(); sys.exit()

        start_color = (0,255,0) if start_button.collidepoint(mp) else (0,200,0)
        quit_color  = (255,0,0) if quit_button.collidepoint(mp) else (200,0,0)
        pygame.draw.rect(gameDisplay, start_color, start_button, border_radius=30)
        pygame.draw.rect(gameDisplay, quit_color,  quit_button,  border_radius=30)

        small_font = pygame.font.SysFont(None, 35)
        start_text, start_rect = text_objects("PLAY", small_font, black)
        quit_text,  quit_rect  = text_objects("EXIT", small_font, black)
        start_rect.center = start_button.center; quit_rect.center = quit_button.center
        gameDisplay.blit(start_text, start_rect); gameDisplay.blit(quit_text, quit_rect)

        pygame.display.update(); clock.tick(60)

# ---------------- Pause / Crash Menus (unchanged visuals) ----------------
def countdown(screen):
    font = pygame.font.Font(None, 100)
    for count in ["READY","SET","GO!"]:
        if beep: beep.play()
        for alpha in range(0, 256, 10):
            screen.blit(background,(0,0))
            text = font.render(count, True, red); text.set_alpha(alpha)
            text_surface = pygame.Surface(text.get_size(), pygame.SRCALPHA)
            text_surface.blit(text, (0, 0))
            text_rect = text.get_rect(center=(display_width // 2, display_height // 2))
            screen.blit(text_surface, text_rect)
            pygame.display.update(); pygame.time.delay(20)
        pygame.time.delay(150)

def pause_menu(resume_callback):
    paused = True; button_click.play(); pygame.time.delay(150)
    while paused:
        gameDisplay.blit(background, (0, 0))
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Paused", large_text, red)
        text_rect.center = (display_width / 2, display_height / 2 - 50); gameDisplay.blit(text_surf, text_rect)
        resume_button = pygame.Rect(display_width/2 - 110, display_height/2 + 20, 100, 50)
        quit_button   = pygame.Rect(display_width/2 + 10,  display_height/2 + 20, 100, 50)
        mp = pygame.mouse.get_pos()
        resume_color = (0,255,0) if resume_button.collidepoint(mp) else (0,200,0)
        quit_color   = (255,0,0) if quit_button.collidepoint(mp) else (200,0,0)
        pygame.draw.rect(gameDisplay, resume_color, resume_button, border_radius=20)
        pygame.draw.rect(gameDisplay, quit_color,   quit_button,   border_radius=20)
        small_font = pygame.font.SysFont(None, 35)
        resume_text, resume_rect = text_objects("Resume", small_font, black)
        quit_text,   quit_rect   = text_objects("Quit", small_font, black)
        resume_rect.center = resume_button.center; quit_rect.center = quit_button.center
        gameDisplay.blit(resume_text, resume_rect); gameDisplay.blit(quit_text, quit_rect)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p: paused = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if resume_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play(); pygame.time.delay(150)
                    countdown(gameDisplay); resume_callback(); paused = False
                elif quit_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play(); pygame.time.delay(150); game_intro()

def crash_menu(resume_callback):
    menu_running = True
    while menu_running:
        gameDisplay.blit(background, (0, 0))
        large_text = pygame.font.Font('freesansbold.ttf', 50)
        text_surf, text_rect = text_objects("Game Over!", large_text, white)
        text_rect.center = (display_width / 2, display_height / 2 - 50); gameDisplay.blit(text_surf, text_rect)
        resume_button = pygame.Rect(display_width/2 - 110, display_height/2 + 20, 100, 50)
        quit_button   = pygame.Rect(display_width/2 + 10,  display_height/2 + 20, 100, 50)
        mp = pygame.mouse.get_pos()
        resume_color = (0,255,0) if resume_button.collidepoint(mp) else (0,200,0)
        quit_color   = (255,0,0) if quit_button.collidepoint(mp) else (200,0,0)
        pygame.draw.rect(gameDisplay, resume_color, resume_button, border_radius=20)
        pygame.draw.rect(gameDisplay, quit_color,   quit_button,   border_radius=20)
        small_font = pygame.font.SysFont(None, 35)
        resume_text, resume_rect = text_objects("Resume", small_font, black)
        quit_text,   quit_rect   = text_objects("Quit",   small_font, black)
        resume_rect.center = resume_button.center; quit_rect.center = quit_button.center
        gameDisplay.blit(resume_text, resume_rect); gameDisplay.blit(quit_text, quit_rect)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if resume_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play(); menu_running = False; resume_callback(); return
                elif quit_button.collidepoint(pygame.mouse.get_pos()):
                    button_click.play(); pygame.time.delay(150); game_intro()

# ======================================================================
#                       G A M E P L A Y   L O O P S
# ======================================================================
class Enemy3D:
    def __init__(self, lane_idx, images, z_start, direction=1):
        self.lane_idx = lane_idx
        self.base_x = world_lane_x(lane_idx)
        self.x_offset = 0
        self.z = z_start
        self.direction = direction  # 1 = towards player (same direction camera moves)
        self.image = random.choice(images)
        self.flipped = False

    def update(self, dz):
        # Move relative to camera: enemies approach as camera_z increases
        self.z += dz * self.direction

    def screen_draw(self, camera_x, camera_y, camera_z):
        road_offset = track_curve_at(self.z)
        wx = self.base_x + road_offset + self.x_offset
        rect, scale = draw_scaled_sprite(self.image, wx, 0, self.z, camera_x, camera_y, camera_z)
        return rect, scale

    def recycle(self, camera_z, min_gap=SEGMENT_LENGTH*5, max_gap=SEGMENT_LENGTH*12):
        # Respawn further ahead
        self.z = camera_z + PLAYER_Z_OFFSET + random.randint(min_gap, max_gap)

def player_screen_rect():
    px = display_width//2 - car_width//2
    py = int(display_height*0.8) - car_height//2
    rect = pygame.Rect(px, py, car_width, car_height)
    return rect, px, py

def run_race(mode='oneway'):
    # Camera state
    camera_x = 0.0
    camera_y = CAMERA_Y
    camera_z = 0.0

    # Player lateral within road
    player_x = 0.0  # world offset from road center
    player_speed = 260.0  # world units per second along Z
    speed = player_speed
    speed_target = 500.0
    accel = 60.0
    decel = 300.0

    # Enemies
    enemies = []
    active_imgs = enemyImg if mode == 'oneway' else enemyImg2
    # spawn 5 enemies ahead
    for i in range(5):
        lane = random.randint(0, LANES-1)
        e = Enemy3D(lane, active_imgs, camera_z + PLAYER_Z_OFFSET + (i+3)*SEGMENT_LENGTH, direction=1)
        enemies.append(e)

    # Pause button bars
    pause_x = display_width - 60; pause_y = 10; pause_width = 10; pause_height = 30; gap = 15
    pause_button_rect = pygame.Rect(pause_x, pause_y, pause_width*2 + gap, pause_height)

    dodged = 0
    countdown(gameDisplay)

    running = True
    last = time.perf_counter()
    while running:
        now = time.perf_counter()
        dt = now - last; last = now

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pause_button_rect.collidepoint(pygame.mouse.get_pos()):
                    pause_menu(lambda: run_race(mode)); return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    pause_menu(lambda: run_race(mode)); return

        # Input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= 900 * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += 900 * dt
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            speed = min(speed_target, speed + accel*dt)
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            speed = max(120.0, speed - decel*dt)
        else:
            # gentle converge to cruise
            if speed < speed_target: speed = min(speed_target, speed + accel*0.5*dt)
            if speed > speed_target: speed = max(speed_target, speed - accel*0.5*dt)

        # Clamp player to road
        player_x = max(-PLAYER_MAX_X, min(PLAYER_MAX_X, player_x))

        # Advance camera forward
        camera_z += speed * dt

        # Lateral camera follows player slightly (gives drift feel)
        camera_x = track_curve_at(camera_z) + player_x * 0.6

        # Draw road
        draw_road(camera_x, camera_y, camera_z, speed)

        # Draw enemies (and recycle)
        player_rect, car_px, car_py = player_screen_rect()
        for e in enemies:
            e.update(0)  # z is relative to world; approach due to camera_z growth
            rect, s = e.screen_draw(camera_x, camera_y, camera_z)
            if rect and rect.top > display_height:  # went past screen bottom
                e.recycle(camera_z); dodged += 1

        # Player car (fixed size at bottom)
        draw_car(car_px, car_py)

        # HUD
        pygame.draw.rect(gameDisplay, red, (pause_x, pause_y, pause_width, pause_height))
        pygame.draw.rect(gameDisplay, red, (pause_x + pause_width + gap, pause_y, pause_width, pause_height))
        danger_dodged(dodged)
        show_speed(speed * 0.12)  # tune km/h display

        # Collisions: compare with enemies' on-screen rects
        for e in enemies:
            rect, _ = e.screen_draw(camera_x, camera_y, camera_z)
            if rect and player_rect.colliderect(rect.inflate(-rect.width*0.25, -rect.height*0.4)):
                crash_sound.play()
                show_blast(car_px, car_py)
                crash_menu(lambda: run_race(mode))
                return

        pygame.display.update()
        clock.tick(FPS)

# Public wrappers kept to match your menu wiring
def game_loop():   # ONE-WAY
    run_race('oneway')

def twoway():      # TWO-WAY (uses different enemy set; logic is same here)
    run_race('twoway')

# ---------------- Boot ----------------
def main():
    loading_screen()
    game_intro()

if __name__ == "__main__":
    main()
