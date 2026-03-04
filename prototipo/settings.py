import pygame as pg

pg.init()

LARGURA = 578
ALTURA = 324
FPS = 60

janela = pg.display.set_mode((LARGURA, ALTURA))
pg.display.set_caption("Samurai Hunts")

fonte = pg.font.SysFont("arial", 30)
imagem_fundo = pg.image.load("images/background 1.png")