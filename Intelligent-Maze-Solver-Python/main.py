import pygame
from config import *
from maze import generate_kruskal_maze
from algorithms.pathfinding import ALGORITHMS
from ui.app import MazeSolverApp

def main():
    pygame.init()
    pygame.display.set_caption("Intelligent Maze Solver | Python")
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    clock = pygame.time.Clock()
    app = MazeSolverApp(screen)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                app.handle_event(event)

        app.update(dt)
        app.draw()
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
