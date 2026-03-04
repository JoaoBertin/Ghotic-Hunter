import pygame as pg
from settings import *
from player import Player
from enemy import Minotauro

class Game:

    def __init__(self):
        self.clock = pg.time.Clock()
        self.player = Player()
        self.enemy = Minotauro()
        self.running = True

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
            self.enemy.atualizar_ia(self.player.rect)

            # HITBOX DO PLAYER
            hitbox = self.player.get_hitbox()

            if hitbox and not self.player.acertou:
                if hitbox.colliderect(self.enemy.rect):
                    self.enemy.receber_dano(50)
                    self.player.acertou = True
                    
            self.enemy.verificar_hit(self.player.rect)

            sprite_player = self.player.animar()
            sprite_enemy = self.enemy.animar()

            janela.blit(imagem_fundo, (0, 0))

            if not (self.enemy.morto and self.enemy.death_finished):
                janela.blit(sprite_enemy, self.enemy.rect)

            janela.blit(sprite_player, self.player.rect)

            pg.display.update()

        pg.quit()