import pygame
import os

pygame.init()

inimigo = "Esqueleto\\Esqueleto_2"
acao = "Hurt"

def slice_grid_sheet(image_path, output_folder, rows, cols):
    image = pygame.image.load(image_path)

    sheet_width, sheet_height = image.get_size()

    frame_width = sheet_width // cols
    frame_height = sheet_height // rows

    os.makedirs(output_folder, exist_ok=True)

    frame_index = 0

    for row in range(rows):
        for col in range(cols):

            x = col * frame_width
            y = row * frame_height

            frame_rect = pygame.Rect(x, y, frame_width, frame_height)
            frame = image.subsurface(frame_rect)

            pygame.image.save(frame, f"{output_folder}\\{acao}_{frame_index}.png")

            frame_index += 1

    print("Sprites extraídos com sucesso.")

slice_grid_sheet(f"images\\{inimigo}\\{acao}.png", f"images\\{inimigo}\\{acao}", rows=1, cols=3)

pygame.quit()