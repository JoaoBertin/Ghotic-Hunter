import pygame as pg
import sys
from settings import janela, fonte

def tela_inicio():

    while True:

        janela.fill((0, 0, 0))

        titulo = fonte.render("Samurai Hunts", True, (255,255,255))
        instrucoes = fonte.render("Pressione ENTER para começar", True, (255,255,255))

        janela.blit(titulo, (170,100))
        janela.blit(instrucoes, (80,180))

        pg.display.update()

        for event in pg.event.get():

            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RETURN:
                    return