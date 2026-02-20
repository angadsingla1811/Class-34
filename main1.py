#How to draw a square/rectangle in pygame
import pygame

pygame.init()
screen = pygame.display.set_mode((400,300))
screen.fill((251,255,0))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
     
    pygame.draw.rect(screen, (12, 255, 20), pygame.Rect(155,100,100,100))
    pygame.display.flip()
