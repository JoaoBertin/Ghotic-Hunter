import pygame as pg
import sys

pg.init()

LARGURA = 578
ALTURA = 324

janela = pg.display.set_mode((LARGURA, ALTURA))
pg.display.set_caption("Samurai Hunts")

fonte = pg.font.SysFont("arial", 30)

imagem_fundo = pg.image.load("images/background 1.png")

# =========================
# CARREGAR ANIMAÇÕES
# =========================

def carregar_animacao(personagem, pasta, quantidade, proporcao):
    direita = []
    esquerda = []

    for i in range(quantidade):
        img = pg.image.load(f"images/{personagem}/{pasta}/{pasta}_{i}.png").convert_alpha()
        img = pg.transform.scale(img, (proporcao, proporcao))
        direita.append(img)
        esquerda.append(pg.transform.flip(img, True, False))

    return direita, esquerda

proporcao_samurai = 128
attack1_right, attack1_left = carregar_animacao("Samurai", "Attack_1", 6, proporcao_samurai)
attack2_right, attack2_left = carregar_animacao("Samurai", "Attack_2", 4, proporcao_samurai)
attack3_right, attack3_left = carregar_animacao("Samurai", "Attack_3", 3, proporcao_samurai)

idle_right, idle_left = carregar_animacao("Samurai", "Idle", 6, proporcao_samurai)
walk_right, walk_left = carregar_animacao("Samurai", "Walk", 8, proporcao_samurai)
run_right, run_left = carregar_animacao("Samurai", "Run", 8, proporcao_samurai)
jump_right, jump_left = carregar_animacao("Samurai", "Jump", 12, proporcao_samurai)


proporcao_minotauro = 172
attack_right_minotauro, attack_left_minotauro = carregar_animacao("Minotauro", "Attack", 5, proporcao_minotauro)
dead_right_minotauro, dead_left_minotauro = carregar_animacao("Minotauro", "Dead", 5, proporcao_minotauro)
idle_right_minotauro, idle_left_minotauro = carregar_animacao("Minotauro", "Idle", 10, proporcao_minotauro)
walk_right_minotauro, walk_left_minotauro = carregar_animacao("Minotauro", "Walk", 12, proporcao_minotauro)


# =========================
# TELA INICIAL
# =========================

def tela_inicio():
    while True:
        janela.fill((0, 0, 0))

        titulo = fonte.render("Samurai Hunts", True, (255, 255, 255))
        instrucoes = fonte.render("Pressione ENTER para começar", True, (255, 255, 255))

        janela.blit(titulo, (170, 100))
        janela.blit(instrucoes, (80, 180))

        pg.display.update()

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RETURN:
                    return

# =========================
# JOGO
# =========================

def jogo():
    # ================= HITBOX ATTACK 1 =================
    hitboxes_attack1 = {
    4: (85, 70, 65, 30),
}

    # ================= HITBOX ATTACK 2 =================
    hitboxes_attack2 = {
        3: (70, 70, 65, 25),
    }

    # ================= HITBOX ATTACK 3 =================
    hitboxes_attack3 = {
        1: (70, 70, 60, 25),
    }

    acertou = False  # controla dano único por ataque

    ultimo_toque_direita = 0
    ultimo_toque_esquerda = 0
    tempo_double = 300

    correndo = False
    vel_andar = 3
    vel_correr = 6

    estado = "idle"
    direcao = "right"

    frame_index = 0
    frame_timer = 0

    combo = 0
    combo_timer = 0
    max_combo_time = 15

    player_rect = idle_right[0].get_rect()
    player_rect.x = 30
    player_rect.y = 200

    vel_y = 0
    gravidade = 0.5
    forca_pulo = -10
    no_chao = False

    clock = pg.time.Clock()
    loop = True


    # MINOTAURO
    minotauro_rect = idle_right_minotauro[0].get_rect()
    minotauro_rect.x = 350
    minotauro_rect.bottom = ALTURA
    minotauro_vida = 100
    direcao_minotauro = "left"
    estado_inimigo = "iddle"

    enemy_speed = 1
    enemy_detect_range = 250
    enemy_attack_range = 60
    enemy_attack_cooldown = 1500  # ms
    enemy_last_attack_time = 0
    enemy_attack_duration = 600   # ms duração animação
    enemy_is_attacking = False
    enemy_attack_start_time = 0
    enemy_hit_applied = False

    enemy_is_dead = False
    enemy_death_finished = False

    frame_index_inimigo = 0
    frame_timer_minotauro = 0

    while loop:
        clock.tick(60)

        agora = pg.time.get_ticks()

        # ================= EVENTOS =================
        for event in pg.event.get():

            if event.type == pg.QUIT:
                loop = False

            if event.type == pg.KEYDOWN:

                if event.key == pg.K_RIGHT:
                    if agora - ultimo_toque_direita < tempo_double:
                        correndo = True
                    ultimo_toque_direita = agora

                if event.key == pg.K_LEFT:
                    if agora - ultimo_toque_esquerda < tempo_double:
                        correndo = True
                    ultimo_toque_esquerda = agora

                if event.key == pg.K_SPACE:
                    if estado != "attack":
                        combo = 1
                        estado = "attack"
                        frame_index = 0
                        combo_timer = 0
                        acertou = False
                    else:
                        if combo < 3:
                            combo += 1
                            frame_index = 0
                            acertou = False

        # ================= MOVIMENTO =================

        teclas = pg.key.get_pressed()
        movendo = False

        if estado != "attack":

            if teclas[pg.K_LEFT]:
                direcao = "left"
                movendo = True

                if correndo:
                    player_rect.x -= vel_correr
                    if estado != "run":
                        estado = "run"
                        frame_index = 0
                else:
                    player_rect.x -= vel_andar
                    if estado != "walk":
                        estado = "walk"
                        frame_index = 0

            elif teclas[pg.K_RIGHT]:
                direcao = "right"
                movendo = True

                if correndo:
                    player_rect.x += vel_correr
                    if estado != "run":
                        estado = "run"
                        frame_index = 0
                else:
                    player_rect.x += vel_andar
                    if estado != "walk":
                        estado = "walk"
                        frame_index = 0

            if not movendo and no_chao:
                if estado != "idle":
                    estado = "idle"
                    frame_index = 0

            if not teclas[pg.K_LEFT] and not teclas[pg.K_RIGHT]:
                correndo = False

            if teclas[pg.K_UP] and no_chao:
                vel_y = forca_pulo
                no_chao = False
                estado = "jump"
                frame_index = 0

        # ================= GRAVIDADE =================

        vel_y += gravidade
        player_rect.y += vel_y

        if player_rect.bottom >= ALTURA:
            player_rect.bottom = ALTURA
            vel_y = 0
            no_chao = True
            if estado == "jump":
                estado = "idle"

        # ================= ANIMAÇÃO =================

        frame_timer += 1
        if frame_timer >= 6:
            frame_timer = 0
            frame_index += 1

        if estado == "idle":
            if frame_index >= len(idle_right):
                frame_index = 0
            sprite = idle_right[frame_index] if direcao == "right" else idle_left[frame_index]

        elif estado == "walk":
            if frame_index >= len(walk_right):
                frame_index = 0
            sprite = walk_right[frame_index] if direcao == "right" else walk_left[frame_index]

        elif estado == "run":
            if frame_index >= len(run_right):
                frame_index = 0
            sprite = run_right[frame_index] if direcao == "right" else run_left[frame_index]

        elif estado == "jump":
            if frame_index >= len(jump_right):
                frame_index = len(jump_right) - 1
            sprite = jump_right[frame_index] if direcao == "right" else jump_left[frame_index]

        elif estado == "attack":

            if combo == 1:
                frames = attack1_right if direcao == "right" else attack1_left
            elif combo == 2:
                frames = attack2_right if direcao == "right" else attack2_left
            else:
                frames = attack3_right if direcao == "right" else attack3_left

            if frame_index >= len(frames):
                combo_timer += 1
                if combo_timer >= max_combo_time or combo == 3:
                    estado = "idle"
                    combo = 0
                    combo_timer = 0
                    frame_index = 0
                    acertou = False
                else:
                    frame_index = len(frames) - 1

            sprite = frames[frame_index]

        # ================= IA INIMIGO =================

        distancia = player_rect.centerx - minotauro_rect.centerx
        distancia_abs = abs(distancia)

        # ---------------- MORTE ----------------
        if minotauro_vida <= 0 and not enemy_is_dead:
            estado_inimigo = "dead"
            frame_index_inimigo = 0
            enemy_is_dead = True
            enemy_is_attacking = False

        # ---------------- SE NÃO ESTIVER MORTO ----------------
        if not enemy_is_dead:

            # -------- ATAQUE --------
            if distancia_abs <= enemy_attack_range:

                if (not enemy_is_attacking and
                    agora - enemy_last_attack_time >= enemy_attack_cooldown):

                    estado_inimigo = "attack"
                    frame_index_inimigo = 0

                    enemy_is_attacking = True
                    enemy_attack_start_time = agora
                    enemy_last_attack_time = agora
                    enemy_hit_applied = False

            # -------- PERSEGUIR --------
            elif distancia_abs <= enemy_detect_range and not enemy_is_attacking:

                if estado_inimigo != "walk":
                    estado_inimigo = "walk"
                    frame_index_inimigo = 0

                if distancia > 0:
                    minotauro_rect.x += enemy_speed
                    direcao_minotauro = "right"
                else:
                    minotauro_rect.x -= enemy_speed
                    direcao_minotauro = "left"

            # -------- IDLE --------
            elif not enemy_is_attacking:
                if estado_inimigo != "idle":
                    estado_inimigo = "idle"
                    frame_index_inimigo = 0

            minotauro_rect.bottom = ALTURA

        # ---------------- CONTROLE DE ANIMAÇÃO ----------------
        frame_timer_minotauro += 1
        if frame_timer_minotauro >= 6:
            frame_timer_minotauro = 0

            # se morto, só anima até acabar
            if estado_inimigo == "dead":
                if not enemy_death_finished:
                    frame_index_inimigo += 1
            else:
                frame_index_inimigo += 1

        # ---------------- SELEÇÃO DE SPRITE ----------------
        if estado_inimigo == "idle":

            if frame_index_inimigo >= len(idle_right_minotauro):
                frame_index_inimigo = 0

            sprite_inimigo = (
                idle_right_minotauro[frame_index_inimigo]
                if direcao_minotauro == "right"
                else idle_left_minotauro[frame_index_inimigo]
            )

        elif estado_inimigo == "walk":

            if frame_index_inimigo >= len(walk_right_minotauro):
                frame_index_inimigo = 0

            sprite_inimigo = (
                walk_right_minotauro[frame_index_inimigo]
                if direcao_minotauro == "right"
                else walk_left_minotauro[frame_index_inimigo]
            )

        elif estado_inimigo == "attack":

            if frame_index_inimigo >= len(attack_right_minotauro):
                frame_index_inimigo = len(attack_right_minotauro) - 1

            sprite_inimigo = (
                attack_right_minotauro[frame_index_inimigo]
                if direcao_minotauro == "right"
                else attack_left_minotauro[frame_index_inimigo]
            )

            # HIT WINDOW
            if frame_index_inimigo == 2 and not enemy_hit_applied:

                if minotauro_rect.colliderect(player_rect):
                    print("PLAYER TOMOU DANO!")

                enemy_hit_applied = True

        elif estado_inimigo == "dead":

            if frame_index_inimigo >= len(dead_right_minotauro):
                frame_index_inimigo = len(dead_right_minotauro) - 1
                enemy_death_finished = True

            sprite_inimigo = (
                dead_right_minotauro[frame_index_inimigo]
                if direcao_minotauro == "right"
                else dead_left_minotauro[frame_index_inimigo]
            )

        # ---------------- FINALIZA ATAQUE ----------------
        if enemy_is_attacking:
            if agora - enemy_attack_start_time >= enemy_attack_duration:
                enemy_is_attacking = False
                estado_inimigo = "idle"
                frame_index_inimigo = 0

        # ================= HITBOX POR FRAME =================
        # A hitbox agora aparece apenas nos frames específicos do ataque

        hitbox = None

        if estado == "attack":

            # Escolhe qual tabela usar dependendo do combo
            if combo == 1:
                tabela = hitboxes_attack1
            elif combo == 2:
                tabela = hitboxes_attack2
            elif combo == 3:
                tabela = hitboxes_attack3
            else:
                tabela = {}  # pode criar outras tabelas depois

            # Se o frame atual tiver hitbox definida
            if frame_index in tabela:

                offset_x, offset_y, largura, altura = tabela[frame_index]

                if direcao == "right":
                    hitbox = pg.Rect(
                        player_rect.x + offset_x,
                        player_rect.y + offset_y,
                        largura,
                        altura
                    )
                else:
                    hitbox = pg.Rect(
                        player_rect.x + 128 - offset_x - largura,
                        player_rect.y + offset_y,
                        largura,
                        altura
                    )

                # Colisão
                if hitbox.colliderect(minotauro_rect) and not acertou:
                    minotauro_vida -= 50
                    acertou = True
                    print("ACERTOU! Vida inimigo:", minotauro_vida)

        # ================= DESENHO =================

        janela.blit(imagem_fundo, (0, 0))

        if not (enemy_is_dead and enemy_death_finished):
            janela.blit(sprite_inimigo, minotauro_rect)

        janela.blit(sprite, player_rect)

        if hitbox:
            pg.draw.rect(janela, (0, 255, 0), hitbox, 3)

        pg.display.update()

    pg.quit()


# ================= EXECUÇÃO =================

tela_inicio()
jogo()