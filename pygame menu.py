import pygame
import sys


pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My First Pygame Window")

# Define colors (R, G, B)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)


clock = pygame.time.Clock()


while True:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  
            pygame.quit()
            sys.exit()

    screen.fill(BLUE)

    
    pygame.draw.rect(screen, WHITE, (350, 250, 100, 100))

    # Update the display
    pygame.display.flip()

   
    clock.tick(60)
