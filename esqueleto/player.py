import pygame
from pygame.math import Vector2
from esqueleto.settings import GRAVITY, PLAYER_SPEED, JUMP_FORCE

class Player:
    def __init__(self, x, y):
        self.position = Vector2(x, y)
        self.velocity = Vector2(0, 0)
        self.size = (40, 60)

        self.rect = pygame.Rect(x, y, *self.size)
        self.on_ground = False

        self.attacking = False
        self.attack_rect = pygame.Rect(0, 0, 40, 10)
        self.attack_duration = 0

    def handle_input(self):
        keys = pygame.key.get_pressed()

        self.velocity.x = 0

        if keys[pygame.K_a]:
            self.velocity.x = -PLAYER_SPEED
        if keys[pygame.K_d]:
            self.velocity.x = PLAYER_SPEED

        if keys[pygame.K_SPACE] and self.on_ground:
            self.velocity.y = JUMP_FORCE
            self.on_ground = False

        if keys[pygame.K_j]:
            self.attacking = True
            self.attack_duration = 0.2

    def apply_gravity(self, dt):
        self.velocity.y += GRAVITY * dt

    def update(self, dt, ground):
        self.handle_input()
        self.apply_gravity(dt)

        # Atualiza posição (equação vetorial)
        self.position += self.velocity * dt
        self.rect.topleft = self.position

        # Colisão com chão
        if self.rect.colliderect(ground):
            self.rect.bottom = ground.top
            self.position.y = self.rect.y
            self.velocity.y = 0
            self.on_ground = True

        # Atualiza ataque
        if self.attacking:
            self.attack_duration -= dt
            self.attack_rect.topleft = (self.rect.right, self.rect.centery - 5)

            if self.attack_duration <= 0:
                self.attacking = False

    def draw(self, screen):
        pygame.draw.rect(screen, (200, 50, 50), self.rect)

        # Cabeça
        pygame.draw.circle(
            screen,
            (255, 220, 180),
            (self.rect.centerx, self.rect.top - 10),
            10
        )

        # Chicote (segmento de reta)
        if self.attacking:
            pygame.draw.rect(screen, (255, 255, 0), self.attack_rect)