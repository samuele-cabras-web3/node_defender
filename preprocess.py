import pygame

pygame.init()

screen = pygame.display.set_mode(
    (900, 1110)
    )
screen_rect = screen.get_rect()

clock = pygame.time.Clock()