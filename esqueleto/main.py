import pygame
from esqueleto.game import Game
from esqueleto.settings import WIDTH, HEIGHT, FPS

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mini Vampire Hunter")
    clock = pygame.time.Clock()

    game = Game(screen)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000  # delta time em segundos

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        game.update(dt)
        game.draw()

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()