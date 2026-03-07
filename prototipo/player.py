import pygame as pg
from animation_loader import carregar_animacao
from settings import ALTURA

class Player:

    def __init__(self):
        proporcao = 128
        # Animações existentes
        self.attack1_r, self.attack1_l = carregar_animacao("Samurai", 0, "Attack_1", 6, proporcao)
        self.attack2_r, self.attack2_l = carregar_animacao("Samurai", 0, "Attack_2", 4, proporcao)
        self.attack3_r, self.attack3_l = carregar_animacao("Samurai", 0, "Attack_3", 3, proporcao)
        self.idle_r, self.idle_l = carregar_animacao("Samurai", 0, "Idle", 6, proporcao)
        self.walk_r, self.walk_l = carregar_animacao("Samurai", 0, "Walk", 8, proporcao)
        self.run_r, self.run_l = carregar_animacao("Samurai", 0, "Run", 8, proporcao)
        self.jump_r, self.jump_l = carregar_animacao("Samurai", 0, "Jump", 12, proporcao)
        self.shield_r, self.shield_l = carregar_animacao("Samurai", 0, "Shield", 2, proporcao)
        
        # --- NOVA ANIMAÇÃO: MORTE ---
        self.dead_r, self.dead_l = carregar_animacao("Samurai", 0, "Dead", 3, proporcao)

        self.rect = self.idle_r[0].get_rect()
        self.rect.x = 30
        self.rect.y = 300

        self.vel_andar, self.vel_correr = 3, 6
        self.correndo = False
        self.ultimo_toque_direita, self.ultimo_toque_esquerda = 0, 0
        self.tempo_double = 300
        self.estado, self.direcao = "idle", "right"
        self.frame_index, self.frame_timer = 0, 0
        self.vel_y, self.gravidade, self.forca_pulo = 0, 0.5, -10
        self.no_chao = False
        self.combo, self.combo_timer, self.max_combo_time = 0, 0, 15
        self.acertou = False
        self.hitboxes = { 1: {4: (40, 30, 25, 20)}, 2: {3: (40, 30, 25, 20)}, 3: {1: (40, 30, 25, 20)} }

        # --- ATRIBUTOS DE STATUS ---
        self.max_hp = 100
        self.hp = 100
        self.max_shield = 100
        self.shield = 0 
        self.protegido = False 
        
        # Controle de Morte
        self.dead = False

        # Mecânica de Dano Extra
        self.dano_base = 50
        self.dano_extra_ativo = False
        self.multiplicador_dano = 1.0

    def handle_input(self, events):
        # Bloqueia qualquer entrada se o personagem estiver morto
        if self.dead:
            return

        agora = pg.time.get_ticks()
        for event in events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RIGHT:
                    if agora - self.ultimo_toque_direita < self.tempo_double: self.correndo = True
                    self.ultimo_toque_direita = agora
                if event.key == pg.K_LEFT:
                    if agora - self.ultimo_toque_esquerda < self.tempo_double: self.correndo = True
                    self.ultimo_toque_esquerda = agora
                if event.key == pg.K_SPACE:
                    if self.estado != "attack" and self.estado != "shield":
                        self.combo, self.estado, self.frame_index, self.acertou = 1, "attack", 0, False
                    elif self.combo < 3 and self.estado == "attack":
                        self.combo, self.frame_index, self.acertou = self.combo + 1, 0, False

        teclas = pg.key.get_pressed()
        movendo = False
        
        if teclas[pg.K_s] and self.no_chao and self.estado != "attack":
            self.estado = "shield"
            self.protegido = True
            self.correndo = False
        else:
            self.protegido = False
            if self.estado == "shield":
                self.estado = "idle"

        if self.estado != "attack" and self.estado != "shield":
            if teclas[pg.K_LEFT]:
                self.direcao, movendo = "left", True
                self.rect.x -= self.vel_correr if self.correndo else self.vel_andar
                self.estado = "run" if self.correndo else "walk"
            elif teclas[pg.K_RIGHT]:
                self.direcao, movendo = "right", True
                self.rect.x += self.vel_correr if self.correndo else self.vel_andar
                self.estado = "run" if self.correndo else "walk"
            
            if not movendo and self.no_chao: self.estado = "idle"
            if not teclas[pg.K_LEFT] and not teclas[pg.K_RIGHT]: self.correndo = False
            if teclas[pg.K_UP] and self.no_chao:
                self.vel_y, self.no_chao, self.estado, self.frame_index = self.forca_pulo, False, "jump", 0

    def verificar_morte(self):
        """Ativa o estado de morte se o HP for zero"""
        if self.hp <= 0 and not self.dead:
            self.dead = True
            self.estado = "dead"
            self.frame_index = 0

    def aplicar_gravidade(self):
        self.vel_y += self.gravidade
        self.rect.y += self.vel_y
        if self.rect.bottom >= ALTURA - 250:
            self.rect.bottom, self.vel_y, self.no_chao = ALTURA, 0, True

    def get_hitbox(self):
        # Se estiver morto, não pode ter hitbox de ataque
        if self.estado != "attack" or self.dead: return None
        tabela = self.hitboxes.get(self.combo, {})
        if self.frame_index in tabela:
            off_x, off_y, larg, alt = tabela[self.frame_index]
            if self.direcao == "right": return pg.Rect(self.rect.x + off_x, self.rect.y + off_y, larg, alt)
            else: return pg.Rect(self.rect.x + 128 - off_x - larg, self.rect.y + off_y, larg, alt)
        return None

    def animar(self):
        self.frame_timer += 1
        # Se estiver morto, a animação pode ser um pouco mais lenta
        limite_frame = 10 if self.dead else 6
        
        if self.frame_timer >= limite_frame:
            self.frame_timer, self.frame_index = 0, self.frame_index + 1
        
        if self.estado == "dead":
            frames = self.dead_r if self.direcao == "right" else self.dead_l
        elif self.estado == "idle": 
            frames = self.idle_r if self.direcao == "right" else self.idle_l
        elif self.estado == "walk": 
            frames = self.walk_r if self.direcao == "right" else self.walk_l
        elif self.estado == "run": 
            frames = self.run_r if self.direcao == "right" else self.run_l
        elif self.estado == "jump": 
            frames = self.jump_r if self.direcao == "right" else self.jump_l
        elif self.estado == "attack":
            if self.combo == 1: frames = self.attack1_r if self.direcao == "right" else self.attack1_l
            elif self.combo == 2: frames = self.attack2_r if self.direcao == "right" else self.attack2_l
            else: frames = self.attack3_r if self.direcao == "right" else self.attack3_l
        elif self.estado == "shield":
            frames = self.shield_r if self.direcao == "right" else self.shield_l

        if self.frame_index >= len(frames):
            if self.estado == "dead":
                self.frame_index = len(frames) - 1 # Trava no último frame da morte (Samurai caído)
            else:
                self.frame_index = 0
                if self.estado == "attack": self.estado, self.combo = "idle", 0
                if self.estado == "shield": self.frame_index = len(frames) - 1
            
        return frames[self.frame_index]