import pygame

pygame.init()
LARGURA = 1000
ALTURA = 600
relogio = pygame.time.Clock()

nuvens = [
    [150 , 100, 1],
    [450, 180, 2],
    [750, 80, 1],
    [950, 80, 1]
]    

personagem_x = 100
personagem_y = 300
velocidade = 1


tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Dragon Hunter")

rodando = True
estado_de_jogo = "menu"
fonte_titulo = pygame.font.SysFont("arial", 60)
titulo = fonte_titulo.render("Dragon Hunter", True, (255, 255, 255))

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_RIGHT]:
        personagem_x = personagem_x + velocidade
    if teclas[pygame.K_LEFT]:
        personagem_x = personagem_x - velocidade
    if teclas[pygame.K_UP]:
        personagem_y = personagem_y - velocidade
    if teclas[pygame.K_DOWN]:
        personagem_y = personagem_y + velocidade

    

  


    # Fundo do jogo
    tela.fill((100, 180, 255))
    if estado_de_jogo == "menu":
            tela.blit(titulo, (250, 150))
    

    # Movimentação das nuvens
    for nuvem in nuvens:
        nuvem[0] -= nuvem[2]

        # Se a nuvem sair da tela, ela reaparece à direita
        if nuvem[0] < -120:
            nuvem[0] = LARGURA

        # Desenhando a nuvem
        x = nuvem[0]
        y = nuvem[1]

        pygame.draw.rect(tela, (255, 255, 255), (x, y, 60, 25))
        pygame.draw.rect(tela, (255, 255, 255), (x + 15, y - 15, 35, 25))
        pygame.draw.rect(tela, (255, 255, 255), (x + 40, y, 40, 25))
        pygame.draw.rect(tela, (255, 0, 0), (personagem_x, personagem_y, 50, 80))

    # Atualização da tela
    pygame.display.flip()

    # Limite de 60 atualizações por segundo
    relogio.tick(60)

pygame.quit()

