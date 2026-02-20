#How to draw a circle in pygame
import pygame

pygame.init()
screen = pygame.display.set_mode((400,400))
screen.fill((7, 252, 3))
color = (252, 3, 3)
pygame.draw.circle(screen, color, (100,200), 50)
pygame.draw.circle(screen, (80, 5, 255), (100,200), 55, 3)
pygame.draw.circle(screen, color, (300,200), 50, 3)

done = True

while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False
        
    pygame.display.update()

pygame.quit