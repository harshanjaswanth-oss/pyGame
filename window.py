import pygame 
pygame.init()

screen=pygame.display.set_mode((800,600))
image = pygame.image.load("parrot.png")
image=pygame.transform.scale(image,(200,200))
done=False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    screen.blit(image,(100,100))
    pygame.display.flip()
    

