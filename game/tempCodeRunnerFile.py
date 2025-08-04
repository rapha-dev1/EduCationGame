import pygame
import os
from sys import exit

pygame.init()

# CONFIGURAÇÕES INICIAIS
LARGURA = 1280
ALTURA = 720
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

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
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-1-edu-front.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-2-edu-back.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-3-edu-left.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-10-edu-right-1.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-4-edu-front-1.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-5-edu-front-2.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-6-edu-back-1.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-7-edu-back-2.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-8-edu-left-1.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-9-edu-left-2.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-10-edu-right-1.png'),
    os.path.join('assets', 'imgs', 'sprites-edu', 'sprite-11-edu-right-2.png')
]

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption('Jogo do Edu')

class Edu(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y):
        super().__init__()
        self.velocidade_normal = 1
        self.velocidade_corrida = 5
        self.velocidade = self.velocidade_normal
        self.vel_x = 0
        self.vel_y = 0
        self.contador_animacao = 0
        self.indice_frame = 0
        self.direcao = "front"

        self.sprites = {
            "front": [
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[0])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[4])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[5])).convert_alpha()
            ],
            "back": [
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[1])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[6])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[7])).convert_alpha()
            ],
            "left": [
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[2])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[8])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[9])).convert_alpha()
            ],
            "right": [
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[3])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[10])).convert_alpha(),
                pygame.image.load(os.path.join(CAMINHO_BASE, EDU_SPRITES[11])).convert_alpha()
            ]
        }

        self.image = pygame.transform.scale(self.sprites["front"][0], (64, 76))
        self.rect = self.image.get_rect(center=(pos_x, pos_y))
        self.mask = pygame.mask.from_surface(self.image)

    def atualizar_sprite(self):
        if self.vel_x != 0 or self.vel_y != 0:
            self.contador_animacao += 1
            if self.contador_animacao >= 10:
                self.contador_animacao = 0
                self.indice_frame = (self.indice_frame + 1) % len(self.sprites[self.direcao])
            sprite_atual = self.sprites[self.direcao][self.indice_frame]
            self.image = pygame.transform.scale(sprite_atual, (64, 76))
        else:
            self.image = pygame.transform.scale(self.sprites[self.direcao][0], (64, 76))
            self.indice_frame = 0

        self.mask = pygame.mask.from_surface(self.image)

# CLASSE PAREDE DA MAZE
class Parede(pygame.sprite.Sprite):
    def __init__(self, x, y, tamanho):
        super().__init__()
        self.image = pygame.Surface((tamanho, tamanho))
        self.image.fill(PRETO)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)

# Função para criar a maze com base numa matriz
maze_layout = [
    "111111111111",
    "100000000001",
    "101111110101",
    "100100000001",
    "111101111101",
    "100000000001",
    "111111111111",
]

TAMANHO_BLOCO = 48
OFFSET_Y = 140

grupo_paredes = pygame.sprite.Group()

for i, linha in enumerate(maze_layout):
    for j, bloco in enumerate(linha):
        if bloco == "1":
            x = j * TAMANHO_BLOCO
            y = i * TAMANHO_BLOCO + OFFSET_Y
            grupo_paredes.add(Parede(x, y, TAMANHO_BLOCO))

# PERSONAGEM
grupo_edu = pygame.sprite.Group()
personagem = Edu(LARGURA // 2, ALTURA // 2)
grupo_edu.add(personagem)

# FUNDO
background = pygame.image.load(os.path.join(CAMINHO_BASE, BG)).convert()

# LOOP PRINCIPAL
clock = pygame.time.Clock()
while True:
    clock.tick(60)
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]:
        velocidade_base = personagem.velocidade_corrida
    else:
        velocidade_base = personagem.velocidade_normal

    personagem.vel_x = 0
    personagem.vel_y = 0

    if teclas[pygame.K_LEFT]:
        personagem.vel_x = -velocidade_base
        personagem.direcao = "left"
    if teclas[pygame.K_RIGHT]:
        personagem.vel_x = velocidade_base
        personagem.direcao = "right"
    if teclas[pygame.K_UP]:
        personagem.vel_y = -velocidade_base
        personagem.direcao = "back"
    if teclas[pygame.K_DOWN]:
        personagem.vel_y = velocidade_base
        personagem.direcao = "front"

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # Movimento + colisão com maze
    personagem.rect.x += personagem.vel_x
    if pygame.sprite.spritecollide(personagem, grupo_paredes, False, pygame.sprite.collide_mask):
        personagem.rect.x -= personagem.vel_x

    personagem.rect.y += personagem.vel_y
    if pygame.sprite.spritecollide(personagem, grupo_paredes, False, pygame.sprite.collide_mask):
        personagem.rect.y -= personagem.vel_y

    # Impede que o Edu saia da tela
    if personagem.rect.left < 0:
        personagem.rect.left = 0
    if personagem.rect.right > LARGURA:
        personagem.rect.right = LARGURA
    if personagem.rect.top < 0:
        personagem.rect.top = 0
    if personagem.rect.bottom > ALTURA:
        personagem.rect.bottom = ALTURA

    personagem.atualizar_sprite()

    TELA.blit(background, (0, 0))
    grupo_paredes.draw(TELA)
    grupo_edu.draw(TELA)
    pygame.display.flip()
