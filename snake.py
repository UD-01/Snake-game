import pygame
import random
import sys

pygame.init()

# Game settings
CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 25
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT

# Colors
BLACK = (0, 0, 0)
GREY  = (40, 40, 40)
GREEN = (0, 200, 90)     # body
LIGHT_GREEN = (120, 255, 150)  # tail
YELLOW = (255, 255, 80)  # head
RED = (255, 70, 70)
WHITE = (255, 255, 255)
WALL = (100, 100, 100)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game — Walls + Head & Tail")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Snake initial position (middle)
snake = [
    (GRID_WIDTH // 2, GRID_HEIGHT // 2),
    (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2),
    (GRID_WIDTH // 2 - 2, GRID_HEIGHT // 2)
]

direction = "RIGHT"
next_direction = "RIGHT"

def spawn_food():
    while True:
        x = random.randint(1, GRID_WIDTH - 2)
        y = random.randint(1, GRID_HEIGHT - 2)
        if (x, y) not in snake:
            return (x, y)

food = spawn_food()


# ---------------------------------------
# GAME OVER SCREEN
# ---------------------------------------
def game_over():
    msg = font.render("GAME OVER — Press SPACE to restart", True, WHITE)
    rect = msg.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(msg, rect)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


# ---------------------------------------
# DRAW EVERYTHING
# ---------------------------------------
def draw():
    screen.fill(PINK)

    # Draw walls
    for x in range(GRID_WIDTH):
        for y in [0, GRID_HEIGHT - 1]:
            pygame.draw.rect(screen, WALL,
                             (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    for y in range(GRID_HEIGHT):
        for x in [0, GRID_WIDTH - 5]:
            pygame.draw.rect(screen, WALL,
                             (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Food
    fx, fy = food
    pygame.draw.rect(
        screen, RED,
        (fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE - 1, CELL_SIZE - 1)
    )

    # Draw snake
    for index, (x, y) in enumerate(snake):
        if index == 0:
            color = YELLOW   # Head
        elif index == len(snake) - 1:
            color = BLACK  # Tail
        else:
            color = YELLOW  # Body

        pygame.draw.rect(screen, color,
                         (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE - 1, CELL_SIZE - 1))

    pygame.display.update()


# ---------------------------------------
# MOVEMENT + COLLISION
# ---------------------------------------
def move_snake():
    head_x, head_y = snake[0]

    if direction == "UP":
        new_head = (head_x, head_y - 1)
    elif direction == "DOWN":
        new_head = (head_x, head_y + 1)
    elif direction == "LEFT":
        new_head = (head_x - 1, head_y)
    else:
        new_head = (head_x + 1, head_y)

    snake.insert(0, new_head)


def check_collisions():
    hx, hy = snake[0]

    # Wall collisions
    if hx == 0 or hx == GRID_WIDTH - 1 or hy == 0 or hy == GRID_HEIGHT - 1:
        return True

    # Self collision
    if snake[0] in snake[1:]:
        return True

    return False


# ---------------------------------------
# MAIN GAME LOOP
# ---------------------------------------
while True:
    clock.tick(10)  # speed

    # KEYBOARD INPUT
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                next_direction = "UP"
            if event.key == pygame.K_DOWN and direction != "UP":
                next_direction = "DOWN"
            if event.key == pygame.K_LEFT and direction != "RIGHT":
                next_direction = "LEFT"
            if event.key == pygame.K_RIGHT and direction != "LEFT":
                next_direction = "RIGHT"

    direction = next_direction
    move_snake()

    # Check collisions
    if check_collisions():
        game_over()
        # Reset game
        snake = [
            (GRID_WIDTH // 2, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2 - 2, GRID_HEIGHT // 2)
        ]
        direction = "RIGHT"
        next_direction = "RIGHT"
        food = spawn_food()

    # Check food
    if snake[0] == food:
        food = spawn_food()  # Grow
    else:
        snake.pop()  # Move forward

    draw()

