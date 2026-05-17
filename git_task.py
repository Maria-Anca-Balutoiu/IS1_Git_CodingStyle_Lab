"""
Task 3 - Inginerie Software 1, Laboratorul 7
Procedural Color Grid - varianta refactorizata.

Modificari fata de codul original:
    1. Respecta normele de coding style: nume sugestive, comentarii,
       indentare consistenta cu 4 spatii, spatiere intre operatori,
       cate o instructiune pe linie.
    2. Grila se regenereaza AUTOMAT o data la 5 secunde (cerinta din enunt),
       pe langa optiunea manuala cu tasta SPACE.
"""

import random

import pygame


# ---------------------------------------------------------------------------
# Constante de configurare (centralizate, usor de modificat)
# ---------------------------------------------------------------------------
GRID_SIZE = 10                # numarul de celule pe latura grilei
CELL_PIXELS = 50              # dimensiunea (in pixeli) a unei celule
WINDOW_SIZE = GRID_SIZE * CELL_PIXELS
BACKGROUND_COLOR = (0, 0, 0)
WINDOW_CAPTION = "Procedural Color Grid (auto-refresh la 5s, SPACE pentru regenerare)"
AUTO_REGENERATE_MS = 5000     # 5 secunde, conform cerintei din enunt
FRAME_RATE_FPS = 60           # limita superioara pentru fluiditatea desenarii


def generate_random_grid(size):
    """Genereaza o grila size x size de culori RGB aleatoare.

    Returneaza o lista de liste, in care fiecare element este un tuplu
    (rosu, verde, albastru) cu valori in intervalul [0, 255].
    """
    grid = []
    for _ in range(size):
        row = []
        for _ in range(size):
            red = random.randint(0, 255)
            green = random.randint(0, 255)
            blue = random.randint(0, 255)
            row.append((red, green, blue))
        grid.append(row)
    return grid


def draw_grid(surface, grid):
    """Deseneaza grila de culori pe suprafata data, celula cu celula."""
    surface.fill(BACKGROUND_COLOR)
    for row_index in range(GRID_SIZE):
        for column_index in range(GRID_SIZE):
            cell_color = grid[row_index][column_index]
            cell_rect = (
                column_index * CELL_PIXELS,
                row_index * CELL_PIXELS,
                CELL_PIXELS,
                CELL_PIXELS,
            )
            pygame.draw.rect(surface, cell_color, cell_rect)
    pygame.display.flip()


def handle_events(current_grid):
    """Proceseaza evenimentele Pygame primite intr-un cadru.

    Returneaza un tuplu (should_continue, new_grid):
        - should_continue: False daca s-a cerut inchiderea ferestrei.
        - new_grid: grila actualizata (regenerata la apasarea SPACE).
    """
    should_continue = True
    new_grid = current_grid

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            should_continue = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            new_grid = generate_random_grid(GRID_SIZE)

    return should_continue, new_grid


def main():
    """Punct de intrare: creeaza fereastra si ruleaza bucla principala."""
    pygame.init()
    try:
        window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
        pygame.display.set_caption(WINDOW_CAPTION)

        clock = pygame.time.Clock()
        color_grid = generate_random_grid(GRID_SIZE)
        last_auto_regeneration_ms = pygame.time.get_ticks()

        is_running = True
        while is_running:
            is_running, color_grid = handle_events(color_grid)

            # Regenerare automata la fiecare AUTO_REGENERATE_MS milisecunde.
            now_ms = pygame.time.get_ticks()
            if now_ms - last_auto_regeneration_ms >= AUTO_REGENERATE_MS:
                color_grid = generate_random_grid(GRID_SIZE)
                last_auto_regeneration_ms = now_ms

            draw_grid(window, color_grid)
            clock.tick(FRAME_RATE_FPS)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
