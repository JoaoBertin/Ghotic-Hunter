import pygame as pg

pg.init()

LARGURA = 1280
ALTURA = 450
FPS = 60

janela = pg.display.set_mode((LARGURA, ALTURA))
pg.display.set_caption("Samurai Hunter")

fonte = pg.font.SysFont("arial", 30)