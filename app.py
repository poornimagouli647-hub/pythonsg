import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen dimensions and grid settings
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
FPS = 12

# Colors (R, G, B)
BLACK = (18, 18, 18)
GRID_COLOR = (30, 30, 30)
GREEN = (46, 204, 113)
HEAD_GREEN = (88, 214, 141)
RED = (231, 76, 60)
WHITE = (236, 240, 241)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 24, bold=True)
game_over_font = pygame.font.SysFont("consolas", 42, bold=True)


def random_food_position(snake: list[tuple[int, int]]) -> tuple[int, int]:
    """Return a grid-aligned food position that does not overlap the snake."""
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake:
            return (x, y)


def draw_grid() -> None:
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))


def draw_score(score: int) -> None:
    label = font.render(f"Score: {score}", True, WHITE)
    screen.blit(label, (12, 10))


def show_game_over(score: int) -> None:
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    screen.blit(overlay, (0, 0))

    over_text = game_over_font.render("GAME OVER", True, RED)
    score_text = font.render(f"Final Score: {score}", True, WHITE)
    restart_text = font.render("Press R to Restart or Q to Quit", True, WHITE)

    screen.blit(over_text, over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))
    screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 5)))
    screen.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))
    pygame.display.flip()


def run_game() -> None:
    start_x = (WIDTH // 2 // CELL_SIZE) * CELL_SIZE
    start_y = (HEIGHT // 2 // CELL_SIZE) * CELL_SIZE

    snake = [
        (start_x, start_y),
        (start_x - CELL_SIZE, start_y),
        (start_x - 2 * CELL_SIZE, start_y),
    ]
    direction = (CELL_SIZE, 0)  # Moving right initially
    next_direction = direction
    food = random_food_position(snake)
    score = 0
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, CELL_SIZE):
                        next_direction = (0, -CELL_SIZE)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -CELL_SIZE):
                        next_direction = (0, CELL_SIZE)
                    elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (CELL_SIZE, 0):
                        next_direction = (-CELL_SIZE, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-CELL_SIZE, 0):
                        next_direction = (CELL_SIZE, 0)
                else:
                    if event.key == pygame.K_r:
                        return run_game()
                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            # Check wall or self collision
            hit_wall = (
                new_head[0] < 0
                or new_head[0] >= WIDTH
                or new_head[1] < 0
                or new_head[1] >= HEIGHT
            )
            hit_self = new_head in snake[:-1] if new_head != food else new_head in snake

            if hit_wall or hit_self:
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = random_food_position(snake)
                else:
                    snake.pop()

        screen.fill(BLACK)
        draw_grid()

        # Draw food
        pygame.draw.rect(screen, RED, (*food, CELL_SIZE, CELL_SIZE), border_radius=4)

        # Draw snake
        for i, segment in enumerate(snake):
            color = HEAD_GREEN if i == 0 else GREEN
            pygame.draw.rect(screen, color, (*segment, CELL_SIZE, CELL_SIZE), border_radius=4)

        draw_score(score)

        if game_over:
            show_game_over(score)
        else:
            pygame.display.flip()

        clock.tick(FPS)


if __name__ == "__main__":
    run_game()