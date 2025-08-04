import pygame
import os
from sys import exit

pygame.init()

# CONFIGURAÇÕES INICIAIS
LARGURA = 1280
ALTURA = 720
PRETO = (0, 0, 0)

# Caminhos de imagem
BG = os.path.join('assets', 'imgs', 'background', 'bg.png')
ESTANTES = {
    "vertical": os.path.join('assets', 'imgs', 'barreiras', 'estante-vertical.png'),
    "retangulo": os.path.join('assets', 'imgs', 'barreiras', 'estante-retangulo.png'),
    "retangulo_curto": os.path.join('assets', 'imgs', 'barreiras', 'estante-retangulo-curto.png'),
    "em_l": os.path.join('assets', 'imgs', 'barreiras', 'estante-em-L.png'),
    "lateral": os.path.join('assets', 'imgs', 'barreiras', 'estante-lateral.png')
}

# Caminho da raiz
CAMINHO_BASE = os.path.dirname(os.path.abspath(__file__))

# Sprites do Edu
EDU_SPRITES = [
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-1-edu-front.png'),     # 0
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-2-edu-back.png'),      # 1
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-3-edu-left.png'),      # 2
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-10-edu-right-1.png'),  # 3
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-4-edu-front-1.png'),   # 4
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-5-edu-front-2.png'),   # 5
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-6-edu-back-1.png'),    # 6
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-7-edu-back-2.png'),    # 7
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-8-edu-left-1.png'),    # 8
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-9-edu-left-2.png'),    # 9
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-10-edu-right-1.png'),  # 10
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-11-edu-right-2.png')   # 11
]

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption('Jogo do Edu')

class Edu(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.velocidade_normal = 1
        self.velocidade_corrida = 5
        self.vel_x = 0
        self.vel_y = 0
        self.contador_animacao = 0
        self.indice_frame = 0
        self.direcao = "front"

        self.sprites = {
            "front": [pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[i])).convert_alpha() for i in [0, 4, 5]],
            "back": [pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[i])).convert_alpha() for i in [1, 6, 7]],
            "left": [pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[i])).convert_alpha() for i in [2, 8, 9]],
            "right": [pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[i])).convert_alpha() for i in [3, 10, 11]]
        }

        # Diminuído de (64, 76) para (50, 60)
        self.tamanho = (50, 60)
        self.image = pygame.transform.scale(self.sprites["front"][0], self.tamanho)
        self.rect = self.image.get_rect(center=(pos_x, pos_y))
        self.mask = pygame.mask.from_surface(self.image)

    def atualizar_sprite(self):
        if self.vel_x != 0 or self.vel_y != 0:
            self.contador_animacao += 1
            if self.contador_animacao >= 10:
                self.contador_animacao = 0
                self.indice_frame = (self.indice_frame + 1) % len(self.sprites[self.direcao])
            self.image = pygame.transform.scale(self.sprites[self.direcao][self.indice_frame], self.tamanho)
        else:
            self.image = pygame.transform.scale(self.sprites[self.direcao][0], self.tamanho)
            self.indice_frame = 0

    def atualizar_mascara(self):
        self.mask = pygame.mask.from_surface(self.image)

class Estante(pygame.sprite.Sprite):
    def __init__(self, tipo, pos_x, pos_y):
        super().__init__()
        imagem_original = pygame.image.load(os.path.join(CAMINHO_BASE, ESTANTES[tipo])).convert_alpha()

        if tipo == "vertical":
            self.image = pygame.transform.scale(imagem_original, (90, 168))
        elif tipo == "retangulo":
            self.image = pygame.transform.scale(imagem_original, (216, 168))
        elif tipo == "retangulo_curto":
            self.image = pygame.transform.scale(imagem_original, (180, 216))
        elif tipo == "em_l":
            self.image = pygame.transform.scale(imagem_original, (180, 231))
        elif tipo == "lateral":
            self.image = pygame.transform.scale(imagem_original, (90, 168))
        else:
            self.image = imagem_original

        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.mask = pygame.mask.from_surface(self.image)

class BlocoMaze(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y, tamanho=40):
        super().__init__()
        self.image = pygame.Surface((tamanho, tamanho))
        self.image.fill((100, 100, 100))
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.mask = pygame.mask.from_surface(self.image)

# Grupos
grupo_estantes = pygame.sprite.Group()
grupo_maze = pygame.sprite.Group()
grupo_edu = pygame.sprite.Group()

# Estantes do topo
grupo_estantes.add(Estante("retangulo", 0, 110))
grupo_estantes.add(Estante("retangulo", 500, 110))
grupo_estantes.add(Estante("retangulo", 750, 110))
grupo_estantes.add(Estante("vertical", 1030, 110))

# Maze simples
maze_layout = [
    "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
    "X       X     X          X     X",
    "X       X     X          X     X",
    "X XXXXX X XXX X XXXX XXXXXX X  X",
    "X     X X   X X    X X      X  X",
    "XXXXX X XXX X XX   X XXXXXX X  X",
    "X     X       XX   X           X",
    "X     X       XX   X           X",
    "X XXXXXXXXXXXXXX   XXXXXXXXX   X",
    "X                              X",
    "X                              X",
    "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
]

tamanho_bloco = 40
offset_y = 290  # Ajustado para descer a maze
for i, linha in enumerate(maze_layout):
    for j, caractere in enumerate(linha):
        if caractere == "X":
            x = j * tamanho_bloco
            y = offset_y + i * tamanho_bloco
            grupo_maze.add(BlocoMaze(x, y, tamanho_bloco))

# Personagem
personagem = Edu(LARGURA // 2, ALTURA // 2)
grupo_edu.add(personagem)

# Fundo
background = pygame.image.load(os.path.join(CAMINHO_BASE, BG)).convert()

# Loop principal
while True:
    teclas = pygame.key.get_pressed()
    velocidade_base = personagem.velocidade_corrida if teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT] else personagem.velocidade_normal
    personagem.vel_x = personagem.vel_y = 0

    if teclas[pygame.K_LEFT]:  personagem.vel_x, personagem.direcao = -velocidade_base, "left"
    if teclas[pygame.K_RIGHT]: personagem.vel_x, personagem.direcao = velocidade_base, "right"
    if teclas[pygame.K_UP]:    personagem.vel_y, personagem.direcao = -velocidade_base, "back"
    if teclas[pygame.K_DOWN]:  personagem.vel_y, personagem.direcao = velocidade_base, "front"

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # Colisões
    personagem.rect.x += personagem.vel_x
    if any(personagem.mask.overlap(e.mask, (e.rect.x - personagem.rect.x, e.rect.y - personagem.rect.y)) for e in grupo_estantes.sprites() + grupo_maze.sprites()):
        personagem.rect.x -= personagem.vel_x

    personagem.rect.y += personagem.vel_y
    if any(personagem.mask.overlap(e.mask, (e.rect.x - personagem.rect.x, e.rect.y - personagem.rect.y)) for e in grupo_estantes.sprites() + grupo_maze.sprites()):
        personagem.rect.y -= personagem.vel_y

    # Limites da tela
    personagem.rect.clamp_ip(pygame.Rect(0, 0, LARGURA, ALTURA))

    personagem.atualizar_sprite()
    personagem.atualizar_mascara()

    TELA.blit(background, (0, 0))
    grupo_estantes.draw(TELA)
    grupo_maze.draw(TELA)
    grupo_edu.draw(TELA)
    pygame.display.flip()