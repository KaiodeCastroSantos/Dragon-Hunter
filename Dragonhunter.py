import pygame

pygame.init()
LARGURA = 1000
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Dragon Hunter")

rodando = True

while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    tela.fill((100, 180, 225))
    pygame.draw.rect(tela, (255, 255, 255, 100), (200, 150, 100, 100))
    pygame.display.flip()


    pygame.display.update()

pygame.quit()

