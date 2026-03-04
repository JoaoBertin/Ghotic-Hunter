import pygame
from esqueleto.player import Player
from esqueleto.enemy import Enemy
from esqueleto.settings import WIDTH, HEIGHT

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.player = Player(100, 350)
        self.enemy = Enemy(600, 350)
        self.ground = pygame.Rect(0, 400, WIDTH, 100)

    def update(self, dt):
        self.player.update(dt, self.ground)
        self.enemy.update(dt)

        # Colisão ataque
        if self.player.attacking:
            if self.enemy.rect.colliderect(self.player.attack_rect):
                self.enemy.alive = False

    def draw(self):
        self.screen.fill((30, 30, 40))

        pygame.draw.rect(self.screen, (60, 200, 60), self.ground)

        self.player.draw(self.screen)
        self.enemy.draw(self.screen)