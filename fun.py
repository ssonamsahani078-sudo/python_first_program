import pygame
import sys

pygame.init()

# Screen setup
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Moving Ball Animation")

# Ball properties
x, y = 50, 200
radius = 20
speed = 5

clock = pygame.time.Clock()

while True:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move ball
    x += speed
    if x > width or x < 0:
        speed = -speed

    pygame.draw.circle(screen, (0, 255, 0), (x, y), radius)

    pygame.display.update()
    clock.tick(60)