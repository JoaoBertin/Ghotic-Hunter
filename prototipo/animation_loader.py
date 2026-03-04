import pygame as pg

def carregar_animacao(personagem, pasta, quantidade, proporcao):
    direita = []
    esquerda = []

    for i in range(quantidade):
        img = pg.image.load(
            f"images/{personagem}/{pasta}/{pasta}_{i}.png"
        ).convert_alpha()

        img = pg.transform.scale(img, (proporcao, proporcao))

        direita.append(img)
        esquerda.append(pg.transform.flip(img, True, False))

    return direita, esquerda