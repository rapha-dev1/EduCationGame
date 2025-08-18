import pygame
import os
from sys import exit

pygame.init()

# start configs
LARGURA = 1280
ALTURA = 720
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

# caminho de imagem
BG = os.path.join('assets', 'imgs', 'background', 'bg.png')
ESTANTES = {
    "vertical": os.path.join('assets', 'imgs', 'barreiras', 'estante-vertical.png'),
    "retangulo": os.path.join('assets', 'imgs', 'barreiras', 'estante-retangulo.png'),
    "retangulo_curto": os.path.join('assets', 'imgs', 'barreiras', 'estante-retangulo-curto.png'),
    "em_l": os.path.join('assets', 'imgs', 'barreiras', 'estante-em-L.png'),
    "lateral": os.path.join('assets', 'imgs', 'barreiras', 'estante-lateral.png')
}

# caminho raiz
CAMINHO_BASE = os.path.dirname(os.path.abspath(__file__))

# sprites-edu
EDU_SPRITES = [
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-1-edu-front.png'),     
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-2-edu-back.png'),      
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-3-edu-left.png'),      
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-10-edu-right-1.png'),  
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-4-edu-front-1.png'),   
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-5-edu-front-2.png'),   
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-6-edu-back-1.png'),    
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-7-edu-back-2.png'),    
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-8-edu-left-1.png'),    
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-9-edu-left-2.png'),    
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-10-edu-right-1.png'),  
    os.path.join('assets','imgs', 'sprites-edu', 'sprite-11-edu-right-2.png')   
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

        self.tamanho = (30, 36)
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
            self.image = pygame.transform.scale(imagem_original, (68, 126))
        elif tipo == "retangulo":
            self.image = pygame.transform.scale(imagem_original, (162, 126))
        elif tipo == "retangulo_curto":
            self.image = pygame.transform.scale(imagem_original, (135, 162))
        elif tipo == "em_l":
            self.image = pygame.transform.scale(imagem_original, (135, 173))
        elif tipo == "lateral":
            self.image = pygame.transform.scale(imagem_original, (68, 126))
        else:
            self.image = imagem_original

        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.mask = pygame.mask.from_surface(self.image)

class BlocoMaze(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y, tamanho=40):
        super().__init__()
        self.image = pygame.Surface((tamanho, tamanho))
        self.image.fill((139, 69, 19))
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.mask = pygame.mask.from_surface(self.image)

class Ponto(pygame.sprite.Sprite):
    def __init__(self, pos_x, pos_y, tamanho=12):
        super().__init__()
        self.image = pygame.Surface((tamanho, tamanho), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 255, 0), (tamanho//2, tamanho//2), tamanho//2)
        self.rect = self.image.get_rect(center=(pos_x, pos_y))

# grupos
grupo_estantes = pygame.sprite.Group()
grupo_maze = pygame.sprite.Group()
grupo_edu = pygame.sprite.Group()
grupo_pontos = pygame.sprite.Group()

# estantes do topo
grupo_estantes.add(Estante("retangulo", 60, 110))
grupo_estantes.add(Estante("retangulo", 500, 110))
grupo_estantes.add(Estante("retangulo", 750, 110))
grupo_estantes.add(Estante("vertical", 1030, 110))

# maze
maze_layout = [
    "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
    "X     X           X           X           X           X       XX",
    "X     X           X           X           X           X       XX",
    "X     X    XXX    X     XXX   X    XXX    X    XXX    X   X   XX",
    "X                 X           X           X           X       XX",
    "X                 X           X           X           X       XX",
    "X   XXXXXXX   XXXXX   XXXXX   X   XXXXX   X   XXXXX   XXXXX   XX",
    "X   X                   X     X       X   X       X           XX",
    "X   X                   X     X       X   X       X           XX",
    "X   X      XX   XXXXX   X     XXXXX   X   XXXXX   X      XX   XX",
    "X   X       X   XXXXX   X     XXXXX   X   XXXXX   X       X   XX",
    "X   XXXXX   X   XXXXX   X   XXXXXXX   X   XXXXX   XXXXX   X   XX",
    "X           X       X           X     X       X           X   XX",
    "X           X       X           X     X       X           X   XX",
    "X   XXXXX   XXXXX   XXXXX   XXXXX     XXXXX   XXXXX   XXXXX   XX",
    "X       X       X       X       X     X               X       XX",
    "X       X       X       X       X     X               X       XX",
    "X   XXXXX   XXXXX   XXXXX   XXXXX     XXXXX   XXXXX   X   X   XX",
    "X                   X                   X       X     X       XX",
    "X                   X                   X       X     X       XX",
    "X   XXXXXXXXXXXXX   XXXXXXXXX   XXXXXXXXX   XXXXXXXXXXXXX   XXXX",
    "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
]

tamanho_bloco = 20 
offset_y = 290  # descer a maze

# criar maze
for i, linha in enumerate(maze_layout):
    for j, caractere in enumerate(linha):
        x = j * tamanho_bloco
        y = offset_y + i * tamanho_bloco
        if caractere == "X":
            grupo_maze.add(BlocoMaze(x, y, tamanho_bloco))

# função para gerar pontos maiores
def gerar_pontos_maiores(grupo_pontos, maze_layout, tamanho_bloco, offset_y, tamanho_ponto=12, espacamento=4):
    grupo_pontos.empty()  # limpa antes de gerar
    for i, linha in enumerate(maze_layout):
        for j, caractere in enumerate(linha):
            if caractere == " " and j % espacamento == 0:
                x = j * tamanho_bloco + tamanho_bloco // 2
                y = offset_y + i * tamanho_bloco + tamanho_bloco // 2
                grupo_pontos.add(Ponto(x, y, tamanho_ponto))

# gerar pontos iniciais
gerar_pontos_maiores(grupo_pontos, maze_layout, tamanho_bloco, offset_y, tamanho_ponto=12, espacamento=4)

# personagem
personagem = Edu(LARGURA // 2, ALTURA // 2)
grupo_edu.add(personagem)

# fundo
background = pygame.image.load(os.path.join(CAMINHO_BASE, BG)).convert()

# pontuação
score = 0
CAMINHO_BASE = os.path.dirname(os.path.abspath(__file__))  # já existe acima no seu código
CAMINHO_FONTE = os.path.join(CAMINHO_BASE, 'assets', 'fonts', 'Daydream.ttf')
fonte = pygame.font.Font(CAMINHO_FONTE, 28)

# main loop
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

    # movimento e colisão com deslizamento
    personagem.rect.x += personagem.vel_x
    if any(personagem.rect.colliderect(obs.rect) for obs in grupo_estantes.sprites() + grupo_maze.sprites()):
        personagem.rect.x -= personagem.vel_x

    personagem.rect.y += personagem.vel_y
    if any(personagem.rect.colliderect(obs.rect) for obs in grupo_estantes.sprites() + grupo_maze.sprites()):
        personagem.rect.y -= personagem.vel_y

    # limite da tela
    personagem.rect.clamp_ip(pygame.Rect(0, 0, LARGURA, ALTURA))

    # colisão com pontos
    pontos_coletados = pygame.sprite.spritecollide(personagem, grupo_pontos, dokill=True)
    score += len(pontos_coletados)

    # regenerar pontos se todos coletados
    if len(grupo_pontos) == 0:
        gerar_pontos_maiores(grupo_pontos, maze_layout, tamanho_bloco, offset_y, tamanho_ponto=12, espacamento=4)

    personagem.atualizar_sprite()
    personagem.atualizar_mascara()

    # desenhar
    TELA.blit(background, (0, 0))
    grupo_estantes.draw(TELA)
    grupo_maze.draw(TELA)
    grupo_pontos.draw(TELA)
    grupo_edu.draw(TELA)

    # desenhar pontuação
    texto_score = fonte.render(f"Score: {score}", True, BRANCO)
    texto_sombra = fonte.render(f"Score: {score}", True, PRETO)
    TELA.blit(texto_sombra, (25, 25))
    TELA.blit(texto_score, (20, 20))

    pygame.display.flip()
