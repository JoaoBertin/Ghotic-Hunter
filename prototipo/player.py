import pygame as pg
from animation_loader import carregar_animacao
from settings import ALTURA

class Player:

    def __init__(self):

        proporcao = 128

        # Animações
        self.attack1_r, self.attack1_l = carregar_animacao("Samurai", 0, "Attack_1", 6, proporcao)
        self.attack2_r, self.attack2_l = carregar_animacao("Samurai", 0, "Attack_2", 4, proporcao)
        self.attack3_r, self.attack3_l = carregar_animacao("Samurai", 0, "Attack_3", 3, proporcao)

        self.idle_r, self.idle_l = carregar_animacao("Samurai", 0, "Idle", 6, proporcao)
        self.walk_r, self.walk_l = carregar_animacao("Samurai", 0, "Walk", 8, proporcao)
        self.run_r, self.run_l = carregar_animacao("Samurai", 0, "Run", 8, proporcao)
        self.jump_r, self.jump_l = carregar_animacao("Samurai", 0, "Jump", 12, proporcao)

        self.rect = self.idle_r[0].get_rect()
        self.rect.x = 30
        self.rect.y = 200

        # Movimento
        self.vel_andar = 3
        self.vel_correr = 6
        self.correndo = False

        self.ultimo_toque_direita = 0
        self.ultimo_toque_esquerda = 0
        self.tempo_double = 300

        # Estado
        self.estado = "idle"
        self.direcao = "right"

        # Animação
        self.frame_index = 0
        self.frame_timer = 0

        # Física
        self.vel_y = 0
        self.gravidade = 0.5
        self.forca_pulo = -10
        self.no_chao = False

        # Combo
        self.combo = 0
        self.combo_timer = 0
        self.max_combo_time = 15
        self.acertou = False
        self.hitboxes = {
            1: {  # combo 1
                4: (85, 70, 65, 30)
            },
            2: {  # combo 2
                3: (70, 70, 65, 25)
            },
            3: {  # combo 3
                1: (70, 70, 60, 25)
            }
        }

    # ================= INPUT =================
    def handle_input(self, events):

        agora = pg.time.get_ticks()

        for event in events:

            if event.type == pg.KEYDOWN:

                if event.key == pg.K_RIGHT:
                    if agora - self.ultimo_toque_direita < self.tempo_double:
                        self.correndo = True
                    self.ultimo_toque_direita = agora

                if event.key == pg.K_LEFT:
                    if agora - self.ultimo_toque_esquerda < self.tempo_double:
                        self.correndo = True
                    self.ultimo_toque_esquerda = agora

                if event.key == pg.K_SPACE:
                    if self.estado != "attack":
                        self.combo = 1
                        self.estado = "attack"
                        self.frame_index = 0
                        self.acertou = False
                    else:
                        if self.combo < 3:
                            self.combo += 1
                            self.frame_index = 0
                            self.acertou = False

        teclas = pg.key.get_pressed()
        movendo = False

        if self.estado != "attack":

            if teclas[pg.K_LEFT]:
                self.direcao = "left"
                movendo = True

                if self.correndo:
                    self.rect.x -= self.vel_correr
                    self.estado = "run"
                else:
                    self.rect.x -= self.vel_andar
                    self.estado = "walk"

            elif teclas[pg.K_RIGHT]:
                self.direcao = "right"
                movendo = True

                if self.correndo:
                    self.rect.x += self.vel_correr
                    self.estado = "run"
                else:
                    self.rect.x += self.vel_andar
                    self.estado = "walk"

            if not movendo and self.no_chao:
                self.estado = "idle"

            if not teclas[pg.K_LEFT] and not teclas[pg.K_RIGHT]:
                self.correndo = False

            if teclas[pg.K_UP] and self.no_chao:
                self.vel_y = self.forca_pulo
                self.no_chao = False
                self.estado = "jump"
                self.frame_index = 0

    # ================= GRAVIDADE =================
    def aplicar_gravidade(self):

        self.vel_y += self.gravidade
        self.rect.y += self.vel_y

        if self.rect.bottom >= ALTURA:
            self.rect.bottom = ALTURA
            self.vel_y = 0
            self.no_chao = True

    def get_hitbox(self):

        if self.estado != "attack":
            return None

        tabela = self.hitboxes.get(self.combo, {})

        if self.frame_index in tabela:

            offset_x, offset_y, largura, altura = tabela[self.frame_index]

            if self.direcao == "right":
                return pg.Rect(
                    self.rect.x + offset_x,
                    self.rect.y + offset_y,
                    largura,
                    altura
                )
            else:
                return pg.Rect(
                    self.rect.x + 128 - offset_x - largura,
                    self.rect.y + offset_y,
                    largura,
                    altura
                )

        return None

    # ================= ANIMAÇÃO =================
    def animar(self):

        self.frame_timer += 1

        if self.frame_timer >= 6:
            self.frame_timer = 0
            self.frame_index += 1

        if self.estado == "idle":
            frames = self.idle_r if self.direcao == "right" else self.idle_l

        elif self.estado == "walk":
            frames = self.walk_r if self.direcao == "right" else self.walk_l

        elif self.estado == "run":
            frames = self.run_r if self.direcao == "right" else self.run_l

        elif self.estado == "jump":
            frames = self.jump_r if self.direcao == "right" else self.jump_l

        elif self.estado == "attack":
            if self.combo == 1:
                frames = self.attack1_r if self.direcao == "right" else self.attack1_l
            elif self.combo == 2:
                frames = self.attack2_r if self.direcao == "right" else self.attack2_l
            else:
                frames = self.attack3_r if self.direcao == "right" else self.attack3_l

        if self.frame_index >= len(frames):
            self.frame_index = 0
            if self.estado == "attack":
                self.estado = "idle"
                self.combo = 0

        return frames[self.frame_index]