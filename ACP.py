import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
WINDOW_TITLE = "My First Pygame Window"
BACKGROUND_COLOR = (30, 144, 255) 


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(WINDOW_TITLE)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND_COLOR)

    pygame.display.flip()

pygame.quit()

