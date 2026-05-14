import random
import pygame

# Dimensiunile grilei și ale ferestrei
GRID_ROWS = 10
GRID_COLS = 10
CELL_SIZE = 50
WINDOW_WIDTH = GRID_COLS * CELL_SIZE
WINDOW_HEIGHT = GRID_ROWS * CELL_SIZE

# Intervalul de regenerare automată (în milisecunde)
REGENERATE_INTERVAL_MS = 5000


def generate_color_grid() -> list[list[tuple[int, int, int]]]:
    """Generează o grilă de culori RGB aleatoare."""
    return [
        [
            (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            for _ in range(GRID_COLS)
        ]
        for _ in range(GRID_ROWS)
    ]


def draw_grid(
    surface: pygame.Surface,
    color_grid: list[list[tuple[int, int, int]]],
) -> None:
    """Desenează grila de culori pe suprafața dată."""
    surface.fill((0, 0, 0))

    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            cell_color = color_grid[row][col]
            cell_rect = (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(surface, cell_color, cell_rect)


def main() -> None:
    """Punctul de intrare principal al aplicației."""
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Procedural Color Grid (Auto-refresh every 5s / SPACE to Regenerate)")

    color_grid = generate_color_grid()

    # Eveniment personalizat pentru regenerarea automată
    REGENERATE_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(REGENERATE_EVENT, REGENERATE_INTERVAL_MS)

    running = True
    while running:
        draw_grid(screen, color_grid)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                # Regenerare manuală la apăsarea SPACE
                color_grid = generate_color_grid()

            elif event.type == REGENERATE_EVENT:
                # Regenerare automată la fiecare 5 secunde
                color_grid = generate_color_grid()

    pygame.quit()


if __name__ == "__main__":
    main()
