import pygame
import random
from collections import deque

# Initialize Pygame
pygame.init()
pygame.key.set_repeat(100, 100)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
TOP_PANEL_HEIGHT = 100
GAME_HEIGHT = SCREEN_HEIGHT - TOP_PANEL_HEIGHT
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = GAME_HEIGHT // GRID_SIZE

# Colors
DARK_SLATE_GRAY = (47, 79, 79)
LIGHT_GRAY = (70, 70, 70)
SNAKE_GREEN = (60, 179, 113)
FOOD_RED = (255, 99, 71)
PANEL_GRAY = (50, 50, 50)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_GREEN = (0, 200, 0)
BUTTON_RED = (200, 0, 0)
BUTTON_WHITE = (220, 220, 220)

# Screen setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")

# Font setup
font = pygame.font.SysFont('Calibri', 24)
title_font = pygame.font.SysFont('Calibri', 72, bold=True)

# Game variables
clock = pygame.time.Clock()
snake_speed = 5
MAX_SPEED = 10

# Button setup
speed_up_button = pygame.Rect(SCREEN_WIDTH - 140, 30, 40, 40)
speed_down_button = pygame.Rect(SCREEN_WIDTH - 190, 30, 40, 40)
settings_button = pygame.Rect(SCREEN_WIDTH - 90, 30, 40, 40)

def get_high_score():
    """Reads the high score from a file."""
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read())
    except (IOError, ValueError):
        return 0

def save_high_score(score):
    """Saves the high score to a file."""
    with open("highscore.txt", "w") as f:
        f.write(str(score))

def draw_grid():
    """Draws the grid lines on the game screen."""
    for x in range(0, SCREEN_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, LIGHT_GRAY, (x, TOP_PANEL_HEIGHT), (x, SCREEN_HEIGHT))
    for y in range(TOP_PANEL_HEIGHT, SCREEN_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, LIGHT_GRAY, (0, y), (SCREEN_WIDTH, y))

def draw_text(text, font, color, surface, x, y, center=False):
    """Draws text on the screen."""
    textobj = font.render(text, 1, color)
    textrect = textobj.get_rect()
    if center:
        textrect.center = (x, y)
    else:
        textrect.topleft = (x, y)
    surface.blit(textobj, textrect)

def draw_snake(snake):
    """Draws the snake on the screen."""
    for i, segment in enumerate(snake):
        rect = pygame.Rect(segment[0] * GRID_SIZE, segment[1] * GRID_SIZE + TOP_PANEL_HEIGHT, GRID_SIZE, GRID_SIZE)
        if i == 0:
            pygame.draw.rect(screen, SNAKE_GREEN, rect, border_radius=7)
            eye_pos1 = (rect.centerx - 5, rect.centery - 5)
            eye_pos2 = (rect.centerx + 5, rect.centery - 5)
            pygame.draw.circle(screen, BLACK, eye_pos1, 3)
            pygame.draw.circle(screen, BLACK, eye_pos2, 3)
        else:
            pygame.draw.rect(screen, SNAKE_GREEN, rect, border_radius=5)

def draw_food(food):
    """Draws the food on the screen."""
    rect = pygame.Rect(food[0] * GRID_SIZE, food[1] * GRID_SIZE + TOP_PANEL_HEIGHT, GRID_SIZE, GRID_SIZE)
    pygame.draw.circle(screen, FOOD_RED, rect.center, GRID_SIZE // 2)
    pygame.draw.line(screen, (0, 100, 0), (rect.centerx, rect.top), (rect.centerx + 5, rect.top - 5), 2)

def draw_button(button, base_color, symbol, mouse_pos, clicked):
    """Draws a button with hover and click effects."""
    hover = button.collidepoint(mouse_pos)
    color = base_color
    if hover:
        color = tuple(min(c + 20, 255) for c in base_color)
    if clicked and hover:
        color = tuple(max(c - 20, 0) for c in base_color)

    pygame.draw.rect(screen, color, button, border_radius=8)
    pygame.draw.rect(screen, WHITE, button, 2, border_radius=8)

    if symbol == '+':
        pygame.draw.line(screen, BLACK, (button.centerx - 8, button.centery), (button.centerx + 8, button.centery), 3)
        pygame.draw.line(screen, BLACK, (button.centerx, button.centery - 8), (button.centerx, button.centery + 8), 3)
    elif symbol == '-':
        pygame.draw.line(screen, BLACK, (button.centerx - 8, button.centery), (button.centerx + 8, button.centery), 3)
    elif symbol == 'settings':
        pygame.draw.circle(screen, BLACK, button.center, 8, 2)
        pygame.draw.circle(screen, BLACK, button.center, 4)

def game_loop():
    """The main game loop."""
    global snake_speed
    
    snake = deque([(GRID_WIDTH // 2, GRID_HEIGHT // 2)])
    snake_direction = (1, 0)
    food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
    score = 0
    high_score = get_high_score()
    clicked = False

    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    clicked = True
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    clicked = False
                    if speed_up_button.collidepoint(event.pos) and snake_speed < MAX_SPEED:
                        snake_speed += 1
                    elif speed_down_button.collidepoint(event.pos) and snake_speed > 1:
                        snake_speed -= 1
                    elif settings_button.collidepoint(event.pos):
                        print("Settings button clicked")
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake_direction != (0, 1):
                    snake_direction = (0, -1)
                elif event.key == pygame.K_DOWN and snake_direction != (0, -1):
                    snake_direction = (0, 1)
                elif event.key == pygame.K_LEFT and snake_direction != (1, 0):
                    snake_direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and snake_direction != (-1, 0):
                    snake_direction = (1, 0)
                elif (event.key == pygame.K_PLUS or event.key == pygame.K_KP_PLUS) and snake_speed < MAX_SPEED:
                    snake_speed += 1
                elif (event.key == pygame.K_MINUS or event.key == pygame.K_KP_MINUS) and snake_speed > 1:
                    snake_speed -= 1

        head = snake[0]
        new_head = (head[0] + snake_direction[0], head[1] + snake_direction[1])
        new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)
        snake.appendleft(new_head)

        if new_head == food:
            score += 1
            if score > high_score:
                high_score = score
                save_high_score(high_score)
            food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        else:
            snake.pop()

        if new_head in list(snake)[1:]:
            running = False

        screen.fill(DARK_SLATE_GRAY)
        pygame.draw.rect(screen, PANEL_GRAY, (0, 0, SCREEN_WIDTH, TOP_PANEL_HEIGHT))
        draw_grid()
        draw_snake(snake)
        draw_food(food)

        draw_text(f"Score: {score}", font, WHITE, screen, 20, 20)
        draw_text(f"High Score: {high_score}", font, WHITE, screen, 20, 55)
        draw_text(f"Speed: {snake_speed}", font, WHITE, screen, 300, 40)

        draw_button(speed_up_button, BUTTON_GREEN, '+', mouse_pos, clicked)
        draw_button(speed_down_button, BUTTON_RED, '-', mouse_pos, clicked)
        draw_button(settings_button, BUTTON_WHITE, 'settings', mouse_pos, clicked)

        pygame.display.update()
        clock.tick(snake_speed)

    game_over_screen(score, high_score)

def game_over_screen(score, high_score):
    """Displays the game over screen."""
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))

    draw_text("Game Over", title_font, WHITE, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 4, center=True)
    draw_text(f"Your Score: {score}", font, WHITE, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, center=True)
    draw_text("Press 'R' to Restart or 'Q' to Quit", font, WHITE, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT * 3 / 4, center=True)
    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_loop()
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()

if __name__ == "__main__":
    game_loop()
