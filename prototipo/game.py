import pygame as pg
from settings import *
from player import Player
from enemy import Enemy

class Game:

    def __init__(self):
        self.clock = pg.time.Clock()
        self.player = Player()
        self.running = True

        # ================= LISTA DINÂMICA DE INIMIGOS =================
        self.enemies = []

        self.criar_inimigos()

    # ==========================================================
    # CRIA INIMIGOS
    # ==========================================================
    def criar_inimigos(self):

        #self.enemies.append(
        #    Enemy("Minotauro", 0, [5, 5, 10, 12], 172, 350, 300, 0.75)
        #)

        #self.enemies.append(
        #    Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 450, 100, 1.5)
        #)

        self.enemies.append(
            Enemy("Esqueleto", "Esqueleto_2", [4, 5, 7, 7], 172, 350, 100, 1.5)
        )

        self.enemies.append(
            Enemy("Lobisomem", "Lobisomem_1", [4, 2, 8, 11], 172, 450, 50, 2)
        )

        #self.enemies.append(
         #   Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 350, 50, 3)
        #)

        #self.enemies.append(
        #    Enemy("Medusa", 0, [10, 3, 7, 0], 172, 450, 100, 0)
        #)

    def run(self):

        while self.running:

            self.clock.tick(FPS)

            events = pg.event.get()

            for event in events:
                if event.type == pg.QUIT:
                    self.running = False

            # INPUT DO PLAYER
            self.player.handle_input(events)

            # UPDATE
            self.player.aplicar_gravidade()

            # HITBOX DO PLAYER
            hitbox = self.player.get_hitbox()

            # ================= UPDATE INIMIGOS =================
            for enemy in self.enemies:

                enemy.atualizar_ia(self.player.rect)

                # PLAYER → ENEMY
                if hitbox and not self.player.acertou:
                    if hitbox.colliderect(enemy.rect):
                        enemy.receber_dano(50)
                        self.player.acertou = True

                # ENEMY → PLAYER
                enemy.verificar_hit(self.player.rect)

            # ================= REMOVER INIMIGOS FINALIZADOS =================
            self.enemies = [
                enemy for enemy in self.enemies
                if not (enemy.morto and enemy.death_finished)
            ]

            # ================= DESENHO =================
            janela.blit(imagem_fundo, (0, 0))
            
            # Desenha inimigos
            for enemy in self.enemies:
                sprite_enemy = enemy.animar()
                janela.blit(sprite_enemy, enemy.rect)

            # Desenha player
            sprite_player = self.player.animar()
            janela.blit(sprite_player, self.player.rect)

            pg.display.update()

        pg.quit()