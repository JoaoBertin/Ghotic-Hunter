import pygame as pg
import sys
from settings import janela, fonte

def desenhar_tecla(superficie, texto, x, y):
    """Desenha um pequeno bloco simulando uma tecla do teclado"""
    largura_tecla = 80 if len(texto) > 1 else 35
    pg.draw.rect(superficie, (200, 200, 200), (x, y, largura_tecla, 30), border_radius=5) # Tecla Cinza
    
    # Fonte interna da tecla
    fonte_tecla = pg.font.SysFont("Arial", 16, bold=True)
    img_tecla = fonte_tecla.render(texto, True, (0, 0, 0)) # Texto Preto
    
    # Centraliza o texto na tecla
    text_rect = img_tecla.get_rect(center=(x + largura_tecla // 2, y + 15))
    superficie.blit(img_tecla, text_rect)

def tela_inicio():
    # Fonte menor para os comandos
    fonte_comandos = pg.font.SysFont("Arial", 20)

    while True:
        janela.fill((0, 0, 0))

        # Títulos Principais
        titulo = fonte.render("Samurai Hunter", True, (255, 255, 255))
        instrucoes = fonte.render("Pressione ENTER para começar", True, (255, 255, 255))

        janela.blit(titulo, (170, 60)) # Subi um pouco o título para caber o guia
        janela.blit(instrucoes, (80, 130))

        # --- SEÇÃO DE COMANDOS (GUIA VISUAL) ---
        y_inicial = 220
        x_col_tecla = 120
        x_col_texto = 220

        # Lista de comandos conforme as mecânicas integradas
        desenhar_tecla(janela, "SETAS", x_col_tecla, y_inicial)
        janela.blit(fonte_comandos.render("Mover e Pular", True, (200, 200, 200)), (x_col_texto, y_inicial + 5))

        desenhar_tecla(janela, "ESPAÇO", x_col_tecla, y_inicial + 40)
        janela.blit(fonte_comandos.render("Atacar (Combo)", True, (200, 200, 200)), (x_col_texto, y_inicial + 45))

        desenhar_tecla(janela, "S", x_col_tecla, y_inicial + 80)
        janela.blit(fonte_comandos.render("Defender / Escudo", True, (200, 200, 200)), (x_col_texto, y_inicial + 85))

        desenhar_tecla(janela, "R", x_col_tecla, y_inicial + 120)
        janela.blit(fonte_comandos.render("Reiniciar (Game Over)", True, (200, 200, 200)), (x_col_texto, y_inicial + 125))

        pg.display.update()

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RETURN:
                    return