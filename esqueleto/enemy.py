import pygame as pg
from pygame.math import Vector2

class Enemy:
    def __init__(self, x, y):
        self.position = Vector2(x, y)
        self.size = (40, 40)
        self.rect = pg.Rect(x, y, *self.size)
        self.alive = True

    # =========================
    # CARREGAR ANIMAÇÕES
    # =========================

    def carregar_animacao(self, inimigo, pasta, quantidade):
        direita = []
        esquerda = []

        for i in range(quantidade):
            img = pg.image.load(f"images/{inimigo}/{pasta}/{pasta}_{i}.png").convert_alpha()
            img = pg.transform.scale(img, (128, 128))
            direita.append(img)
            esquerda.append(pg.transform.flip(img, True, False))

        return direita, esquerda
    
    def minotauro(self):

        def carregar_minotauro(self):
            # Attack
            jump_right, jump_left = self.carregar_animacao("Minotauro", "Attack", 5)

            # Dead
            dead_right, dead_left = self.carregar_animacao("Minotauro", "Dead", 5)

            # Hurt
            hurt_right, hurt_left = self.carregar_animacao("Minotauro", "Hurt", 3)

            # Idle
            idle_right, idle_left = self.carregar_animacao("Minotauro", "Idle", 10)

            # Walk
            walk_right, walk_left = self.carregar_animacao("Minotauro", "Walk", 12)

    def update(self, dt):
        if not self.alive:
            return

    def draw(self, screen):
        if not self.alive:
            return

        pg.draw.rect(screen, (50, 50, 200), self.rect)