import pygame as pg

class Item:
    def __init__(self, x, y, tipo="heal"):
        self.tipo = tipo
        
        # Hitbox pequena para exigir que o player chegue perto
        tamanho_colisao = 20
        self.rect = pg.Rect(x, y, tamanho_colisao, tamanho_colisao)
        
        self.valor_cura = 50
        
        # --- DEFINIÇÃO DE CORES ---
        if self.tipo == "heal":
            self.cor = (255, 0, 0)       # VERMELHO (Vida/Cura)
        elif self.tipo == "shield":
            self.cor = (255, 215, 0)     # DOURADO (Escudo Extra)
        elif self.tipo == "damage":
            self.cor = (0, 0, 255)       # AZUL (Dano Extra) - O azul fica para o poder de ataque
        else:
            self.cor = (255, 255, 255)   # BRANCO (Padrão)

    def desenhar(self, superficie, camera_x=0, camera_y=0):
        rect_tela = pg.Rect(
        self.rect.x - camera_x,
        self.rect.y - camera_y,
        self.rect.width,
        self.rect.height
    )
        pg.draw.rect(superficie, self.cor, rect_tela)
        pg.draw.rect(superficie, (255, 255, 255), rect_tela, 1)