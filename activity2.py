import pygame
pygame.init()
screen = pygame.display.set_mode((500, 500))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    pygame.draw.circle(screen, (50, 253, 15), (300, 300), 50)
    pygame. draw.circle(screen, (50, 255, 50), (100, 100), 50, 3)
    pygame.display.flip()