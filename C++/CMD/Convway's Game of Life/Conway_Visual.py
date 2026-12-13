import pygame
from Conway_Brain import Conway

pygame.init()

WIDTH = 600
HEIGHT = 600

TOP_MARGIN = 50

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conway's Game of Life")

RED = (255, 0, 0)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("Arial", 25)
clock = pygame.time.Clock()


if __name__ == "__main__":
    print("enter dimensions, rows, cols.")
    ROWS = int(input())
    COLS = int(input())

    print("how many generations you want to run")
    gens = int(input())

    CELL_WIDTH = WIDTH // COLS
    CELL_HEIGHT = (HEIGHT - TOP_MARGIN) // ROWS 

    C = Conway(ROWS,COLS,gens)

    curr_gen = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        if curr_gen >= gens: break

        maze = C.get_maze()
        
        screen.fill(BLACK)
        text = font.render(f"Current Generation: {curr_gen}", True, WHITE)
        screen.blit(text, (10, 10))

        for row in range(ROWS):
            for col in range(COLS):
    
                color = GREEN if maze[row][col] == 1 else RED
    
                pygame.draw.rect(
                    screen,
                    color,
                    (
                        col * CELL_WIDTH,
                        TOP_MARGIN + row * CELL_HEIGHT,
                        CELL_WIDTH - 2,
                        CELL_HEIGHT - 2
                    )
                )
        pygame.display.flip()
        clock.tick(1)

        C.run_loop_once()
        curr_gen += 1

    pygame.quit()
