import pygame as pg
from animation_loader import carregar_animacao
from settings import ALTURA

class Enemy:

    def __init__(self, inimigo, variacao, sprites, proporcao, posicao_x, vida, velocidade):
        
        
        # Animações
        self.attack_r, self.attack_l = carregar_animacao(inimigo, variacao, "Attack", sprites[0], proporcao)
        self.dead_r, self.dead_l = carregar_animacao(inimigo, variacao, "Dead", sprites[1], proporcao)
        self.idle_r, self.idle_l = carregar_animacao(inimigo, variacao, "Idle", sprites[2], proporcao)
        # If criado para a Medusa que não deverá te animação de andar, fazendo ela pular essa etapa
        if sprites[3] > 0:
            self.walk_r, self.walk_l = carregar_animacao(inimigo, variacao, "Walk", sprites[3], proporcao)

        self.rect = self.idle_r[0].get_rect()
        self.rect.x = posicao_x
        self.rect.bottom = ALTURA

        self.estado = "idle"
        self.direcao = "left"

        self.frame_index = 0
        self.frame_timer = 0

        self.vida = vida
        self.morto = False
        self.death_finished = False

        # IA
        self.detect_range = 250
        self.attack_range = 60
        self.speed = velocidade

        # Sistema de ataque
        self.attack_cooldown = 1500
        self.last_attack_time = 0

        self.attack_duration = 800
        self.attack_start_time = 0
        self.is_attacking = False

        self.hit_applied = False

    # ================= IA =================
    def atualizar_ia(self, player_rect):

        agora = pg.time.get_ticks()

        # MORTE
        if self.vida <= 0:
            self.estado = "dead"
            self.morto = True
            return

        distancia = player_rect.centerx - self.rect.centerx
        distancia_abs = abs(distancia)

        # SE ESTÁ ATACANDO → NÃO FAZ OUTRA COISA
        if self.is_attacking:
            if agora - self.attack_start_time >= self.attack_duration:
                self.is_attacking = False
                self.estado = "idle"
                self.frame_index = 0
            return

        # ATAQUE
        if (distancia_abs <= self.attack_range and
            agora - self.last_attack_time >= self.attack_cooldown):

            self.estado = "attack"
            self.is_attacking = True
            self.attack_start_time = agora
            self.last_attack_time = agora
            self.frame_index = 0
            self.hit_applied = False
            return

        # PERSEGUIR
        if distancia_abs <= self.detect_range:

            self.estado = "walk"

            if distancia > 0:
                self.rect.x += self.speed
                self.direcao = "right"
            else:
                self.rect.x -= self.speed
                self.direcao = "left"

        else:
            self.estado = "idle"

    # ================= HIT DETECTION =================
    def verificar_hit(self, player_rect):

        if self.estado == "attack":

            # frame específico que aplica dano
            if self.frame_index == 2 and not self.hit_applied:

                if self.rect.colliderect(player_rect):
                    print("PLAYER TOMOU DANO!")

                self.hit_applied = True

    # 
    def receber_dano(self, dano):

        if self.morto:
            return

        self.vida -= dano

        if self.vida <= 0:
            self.estado = "dead"
            self.morto = True
            self.frame_index = 0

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

        elif self.estado == "attack":
            frames = self.attack_r if self.direcao == "right" else self.attack_l

            # Impede loop infinito do ataque
            if self.frame_index >= len(frames):
                self.frame_index = len(frames) - 1

        elif self.estado == "dead":
            frames = self.dead_r if self.direcao == "right" else self.dead_l

            if self.frame_index >= len(frames):
                self.frame_index = len(frames) - 1
                self.death_finished = True

        else:
            frames = self.idle_r

        if self.frame_index >= len(frames):
            self.frame_index = 0

        return frames[self.frame_index]