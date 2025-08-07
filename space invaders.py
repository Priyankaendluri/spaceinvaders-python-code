import pygame
import random
import math

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

# Player
player_img = pygame.Surface((50, 40))
player_img.fill((0, 255, 0))
player_x = WIDTH // 2 - 25
player_y = HEIGHT - 60
player_speed = 5

# Enemy
enemy_img = pygame.Surface((40, 30))
enemy_img.fill((255, 0, 0))
num_enemies = 6
enemy_x = [random.randint(0, WIDTH - 40) for _ in range(num_enemies)]
enemy_y = [random.randint(50, 150) for _ in range(num_enemies)]
enemy_speed_x = [3 for _ in range(num_enemies)]
enemy_speed_y = 40  # drop down distance

# Bullet
bullet_img = pygame.Surface((5, 15))
bullet_img.fill((255, 255, 0))
bullet_x = 0
bullet_y = player_y
bullet_speed = 10
bullet_state = "ready"  # "ready" - you can't see bullet, "fire" - bullet is moving

# Score
score = 0
font = pygame.font.SysFont(None, 36)

def show_score():
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

def player(x, y):
    screen.blit(player_img, (x, y))

def enemy(x, y, i):
    screen.blit(enemy_img, (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img, (x + 22, y))

def is_collision(enemy_x, enemy_y, bullet_x, bullet_y):
    distance = math.sqrt((enemy_x - bullet_x)**2 + (enemy_y - bullet_y)**2)
    return distance < 27

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    screen.fill((0, 0, 30))  # dark blue background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # Keep player in screen
    player_x = max(0, min(player_x, WIDTH - 50))

    # Bullet movement
    if bullet_state == "fire":
        fire_bullet(bullet_x, bullet_y)
        bullet_y -= bullet_speed
        if bullet_y < 0:
            bullet_state = "ready"
            bullet_y = player_y

    # Shoot bullet
    if keys[pygame.K_SPACE] and bullet_state == "ready":
        bullet_x = player_x
        bullet_y = player_y
        fire_bullet(bullet_x, bullet_y)

    # Enemy Movement
    for i in range(num_enemies):
        enemy_x[i] += enemy_speed_x[i]

        # Change direction and move down
        if enemy_x[i] <= 0:
            enemy_speed_x[i] = 3
            enemy_y[i] += enemy_speed_y
        elif enemy_x[i] >= WIDTH - 40:
            enemy_speed_x[i] = -3
            enemy_y[i] += enemy_speed_y

        # Check collision
        if is_collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y):
            bullet_state = "ready"
            bullet_y = player_y
            score += 1
            enemy_x[i] = random.randint(0, WIDTH - 40)
            enemy_y[i] = random.randint(50, 150)

        # Check if enemy reached player
        if enemy_y[i] > HEIGHT - 100:
            running = False  # Game Over

        enemy(enemy_x[i], enemy_y[i], i)

    player(player_x, player_y)
    show_score()
    pygame.display.update()

pygame.quit()

