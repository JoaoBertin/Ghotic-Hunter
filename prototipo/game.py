import pygame as pg
import pytmx
import os
import random
from settings import *
from player import Player
from enemy import Enemy
from item import Item

class Game:
    def __init__(self):
        self.clock = pg.time.Clock()
        self.player = Player()
        self.running = True
        self.game_over = False
        self.vitoria = False  # Estado de vitória
        self.items = []
        self.sala_atual = "cemeterio"

        # MAPAS - Certifique-se de que o Tilesetv3.tsx esteja na mesma pasta
        pasta = os.path.dirname(__file__)
        self.mapas = {
            "cemeterio":   pytmx.load_pygame(os.path.join(pasta, "sum.tmx"),    pixelalpha=True),
            "sala_dois":   pytmx.load_pygame(os.path.join(pasta, "sdois.tmx"),   pixelalpha=True),
            "sala_tres":   pytmx.load_pygame(os.path.join(pasta, "stres.tmx"),   pixelalpha=True),
            "sala_quatro": pytmx.load_pygame(os.path.join(pasta, "squatro.tmx"),  pixelalpha=True),
            "sala_cinco":  pytmx.load_pygame(os.path.join(pasta, "scinco.tmx"),   pixelalpha=True),
            "sala_seis":   pytmx.load_pygame(os.path.join(pasta, "sseis.tmx"),   pixelalpha=True),
            "sala_sete":   pytmx.load_pygame(os.path.join(pasta, "ssete.tmx"),   pixelalpha=True),
            "sala_oito":   pytmx.load_pygame(os.path.join(pasta, "soito.tmx"),   pixelalpha=True),
        }
        self.camera_x = 0
        self.camera_y = 0
        self.enemies = self.criar_inimigos_sala()

    def criar_inimigos_sala(self):
        inimigos = []
        if self.sala_atual == "sala_dois":
            inimigos.append(Enemy("Lobisomem", "Lobisomem_1", [4, 2, 8, 11], 172, 750, 50, 3))

        elif self.sala_atual == "sala_tres":
            inimigos.append(Enemy("Lobisomem", "Lobisomem_1", [4, 2, 8, 11], 172, 650, 50, 3))
            inimigos.append(Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 750, 50, 4))

        elif self.sala_atual == "sala_quatro":
            inimigos.append(Enemy("Lobisomem", "Lobisomem_1", [4, 2, 8, 11], 172, 500, 50, 3))
            inimigos.append(Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 700, 50, 4)) 
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 800, 100, 2.5))

        elif self.sala_atual == "sala_cinco":
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 500, 100, 2.5))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 650, 100, 2.5))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 800, 100, 2.5))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 950, 100, 2.5))

        elif self.sala_atual == "sala_seis":
            inimigos.append(Enemy("Esqueleto", "Esqueleto_2", [4, 5, 7, 7], 172, 500, 100, 2))
            inimigos.append(Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 650, 50, 4))
            inimigos.append(Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 800, 50, 4))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_2", [4, 5, 7, 7], 172, 950, 100, 2))

        elif self.sala_atual == "sala_sete":
            inimigos.append(Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 300, 50, 4))
            inimigos.append(Enemy("Lobisomem", "Lobisomem_2", [7, 2, 8, 9], 128, 400, 50, 4))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 700, 100, 2.5))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_2", [4, 5, 7, 7], 172, 800, 100, 2))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_1", [4, 4, 7, 7], 172, 900, 100, 2.5))
            inimigos.append(Enemy("Esqueleto", "Esqueleto_2", [4, 5, 7, 7], 172, 1000, 100, 2))

        elif self.sala_atual == "sala_oito":
            # Boss Final: Minotauro
            inimigos.append(Enemy("Minotauro", 0, [5, 5, 10, 12], 256, 600, 500, 1))
        return inimigos

    def reiniciar_jogo(self):
        self.player = Player()
        self.items = []
        self.game_over = False
        self.vitoria = False
        self.sala_atual = "cemeterio"
        self.camera_x = 0
        self.camera_y = 0
        self.enemies = self.criar_inimigos_sala()

    def desenhar_mapa(self):
        mapa = self.mapas[self.sala_atual]
        for camada in mapa.visible_layers:
            if isinstance(camada, pytmx.TiledTileLayer):
                for x, y, imagem in camada.tiles():
                    if imagem:
                        janela.blit(imagem, (
                            int(x * mapa.tilewidth - self.camera_x),
                            int(y * mapa.tileheight - self.camera_y)
                        ))

    def desenhar_interface(self, superficie):
        x, y = 20, 20
        largura_total = 200
        altura_vida = 20
        preenchimento_hp = (self.player.hp / self.player.max_hp) * largura_total if self.player.max_hp > 0 else 0

        pg.draw.rect(superficie, (60, 0, 0), (x, y, largura_total, altura_vida))
        pg.draw.rect(superficie, (255, 0, 0), (x, y, preenchimento_hp, altura_vida))
        pg.draw.rect(superficie, (255, 255, 255), (x, y, largura_total, altura_vida), 2)

        y_shield = y + 25
        altura_shield = 10
        preenchimento_sh = (self.player.shield / self.player.max_shield) * largura_total if self.player.max_shield > 0 else 0

        pg.draw.rect(superficie, (50, 50, 50), (x, y_shield, largura_total, altura_shield))
        pg.draw.rect(superficie, (255, 215, 0), (x, y_shield, preenchimento_sh, altura_shield))
        pg.draw.rect(superficie, (255, 255, 255), (x, y_shield, largura_total, altura_shield), 1)

    def exibir_tela_morte(self, superficie):
        overlay = pg.Surface((LARGURA, ALTURA))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        superficie.blit(overlay, (0, 0))
        fonte_grande = pg.font.SysFont("Arial", 80, bold=True)
        fonte_pequena = pg.font.SysFont("Arial", 30)
        texto_morte = fonte_grande.render("GAME OVER", True, (255, 0, 0))
        texto_restart = fonte_pequena.render("Pressione 'R' para Reiniciar", True, (255, 255, 255))
        superficie.blit(texto_morte, (LARGURA // 2 - 200, ALTURA // 2 - 60))
        superficie.blit(texto_restart, (LARGURA // 2 - 160, ALTURA // 2 + 40))

    def exibir_tela_vitoria(self, superficie):
        overlay = pg.Surface((LARGURA, ALTURA))
        overlay.set_alpha(180)
        overlay.fill((0, 50, 0))
        superficie.blit(overlay, (0, 0))
        fonte_grande = pg.font.SysFont("Arial", 80, bold=True)
        fonte_pequena = pg.font.SysFont("Arial", 30)
        texto_vitoria = fonte_grande.render("VITÓRIA!", True, (0, 255, 0))
        texto_sub = fonte_pequena.render("Você derrotou o Minotauro!", True, (255, 255, 255))
        texto_restart = fonte_pequena.render("Pressione 'R' para Recomeçar", True, (255, 255, 255))
        superficie.blit(texto_vitoria, (LARGURA // 2 - 150, ALTURA // 2 - 80))
        superficie.blit(texto_sub, (LARGURA // 2 - 170, ALTURA // 2 + 10))
        superficie.blit(texto_restart, (LARGURA // 2 - 180, ALTURA // 2 + 70))

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            events = pg.event.get()

            for event in events:
                if event.type == pg.QUIT:
                    self.running = False
                if (self.game_over or self.vitoria) and event.type == pg.KEYDOWN:
                    if event.key == pg.K_r:
                        self.reiniciar_jogo()

            if not self.game_over and not self.vitoria:
                self.player.handle_input(events)
                self.player.aplicar_gravidade()
                self.player.verificar_morte()

                if self.player.dead:
                    self.game_over = True

                # TROCA DE SALA
                mapa = self.mapas[self.sala_atual]
                largura_mapa = mapa.width * mapa.tilewidth

                if self.player.rect.right >= largura_mapa:
                    proximas_salas = {
                        "cemeterio": "sala_dois",
                        "sala_dois": "sala_tres",
                        "sala_tres": "sala_quatro",
                        "sala_quatro": "sala_cinco",
                        "sala_cinco": "sala_seis",
                        "sala_seis": "sala_sete",
                        "sala_sete": "sala_oito"
                    }
                    if self.sala_atual in proximas_salas:
                        self.sala_atual = proximas_salas[self.sala_atual]
                        self.player.rect.x = 0
                        self.enemies = self.criar_inimigos_sala()

                # CÂMERA
                self.camera_x = self.player.rect.centerx - LARGURA // 2
                self.camera_x = max(0, min(self.camera_x, largura_mapa - LARGURA))

                hitbox = self.player.get_hitbox()

                # INIMIGOS
                for enemy in self.enemies:
                    enemy.atualizar_ia(self.player.rect)

                    if hitbox and not self.player.acertou:
                        if hitbox.colliderect(enemy.rect):
                            dano_final = self.player.dano_base * self.player.multiplicador_dano
                            enemy.receber_dano(dano_final)
                            self.player.acertou = True
                            # Verifica vitória se for o Minotauro
                            if self.sala_atual == "sala_oito" and enemy.nome == "Minotauro" and enemy.morto:
                                self.vitoria = True

                    if enemy.morto and not enemy.dropped:
                        enemy.dropped = True
                        sorteio = random.random()
                        if sorteio < 0.4:
                            self.items.append(Item(enemy.rect.centerx, enemy.rect.centery, tipo="heal"))
                        elif sorteio < 0.6:
                            self.items.append(Item(enemy.rect.centerx, enemy.rect.centery, tipo="shield"))
                        elif sorteio < 0.2:
                            self.items.append(Item(enemy.rect.centerx, enemy.rect.centery, tipo="damage"))

                    if enemy.verificar_hit(self.player.rect):
                        dano_recebido = 5 if self.player.protegido else 25
                        if self.player.shield > 0:
                            self.player.shield -= dano_recebido
                            if self.player.shield < 0:
                                self.player.hp += self.player.shield
                                self.player.shield = 0
                        else:
                            self.player.hp -= dano_recebido
                        if self.player.hp <= 0:
                            self.player.hp = 0

                self.enemies = [e for e in self.enemies if not (e.morto and e.death_finished)]

                # ITENS
                for item in self.items[:]:
                    if self.player.rect.colliderect(item.rect):
                        if item.tipo == "heal":
                            self.player.hp = min(self.player.max_hp, self.player.hp + 25)
                        elif item.tipo == "shield":
                            self.player.shield = min(self.player.max_shield, self.player.shield + 20)
                        elif item.tipo == "damage":
                            self.player.multiplicador_dano = 2.0
                        self.items.remove(item)

            # DESENHO
            janela.fill((0, 0, 0))
            self.desenhar_mapa()
            self.desenhar_interface(janela)

            for item in self.items:
                item.desenhar(janela, self.camera_x, self.camera_y)

            for enemy in self.enemies:
                janela.blit(enemy.animar(), (enemy.rect.x - self.camera_x, enemy.rect.y - self.camera_y))

            janela.blit(self.player.animar(), (self.player.rect.x - self.camera_x, self.player.rect.y - self.camera_y))

            if self.game_over:
                self.exibir_tela_morte(janela)
            elif self.vitoria:
                self.exibir_tela_vitoria(janela)

            pg.display.update()

        pg.quit()