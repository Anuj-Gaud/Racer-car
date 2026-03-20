import pygame, sys, math

pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Road parameters
road_segments = 200
segment_length = 200
camera_height = 1000
camera_depth = 1 / math.tan(math.radians(60) / 2)

def project(x, y, z, camera_x, camera_y, camera_z):
    dz = z - camera_z
    if dz == 0:   # avoid division by zero
        dz = 0.0001
    scale = camera_depth / dz
    screen_x = int((1 + scale * (x - camera_x)) * WIDTH / 2)
    screen_y = int((1 - scale * (y - camera_y)) * HEIGHT / 2)
    return screen_x, screen_y, scale
 

def draw_road(camera_pos):
    screen.fill((135, 206, 235))  # Sky blue
    road_color = (50, 50, 50)
    grass_color = (16, 200, 16)
    rumble_color = (255, 255, 255)

    base_y = HEIGHT
    base_x = WIDTH // 2
    base_w = WIDTH

    for i in range(road_segments, 0, -1):
        z = i * segment_length
        x1, y1, s1 = project(-1, 0, z, camera_pos[0], camera_pos[1], camera_pos[2])
        x2, y2, s2 = project(1, 0, z, camera_pos[0], camera_pos[1], camera_pos[2])

        road_w1 = int(WIDTH * s1)
        road_w2 = int(WIDTH * s2)

        # Grass
        pygame.draw.polygon(screen, grass_color, [(0, y1), (WIDTH, y1), (WIDTH, y2), (0, y2)])
        # Road
        pygame.draw.polygon(screen, road_color, [
            (x1 - road_w1, y1), (x1 + road_w1, y1),
            (x2 + road_w2, y2), (x2 - road_w2, y2)
        ])
        # Rumble strips
        pygame.draw.polygon(screen, rumble_color, [
            (x1 - road_w1 - 20, y1), (x1 - road_w1, y1),
            (x2 - road_w2, y2), (x2 - road_w2 - 20, y2)
        ])
        pygame.draw.polygon(screen, rumble_color, [
            (x1 + road_w1, y1), (x1 + road_w1 + 20, y1),
            (x2 + road_w2 + 20, y2), (x2 + road_w2, y2)
        ])

def main():
    camera_pos = [0, 150, 0]  # x, y, z
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        camera_pos[2] += 10  # Move forward

        draw_road(camera_pos)
        pygame.display.flip()
        clock.tick(60)

main()
