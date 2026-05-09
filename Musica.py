from pygame import *

# pygame setup
init()
screen = display.set_mode((700, 500))
display.set_caption('Catch')
clock = time.Clock()
running = True
fondo = transform.scale(image.load('snowy_bakground.jpg'), (700, 500))
x1 = 25
y1 = 25

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()

class Objetos(sprite.Sprite):
    def __init__(self, imagen, x, y, velocidad):
        super().__init__()
        self.imagen = transform.scale(image.load(imagen), (70, 70))
        self.x = x
        self.y = y
        self.velocidad = velocidad
        self.direccion = 'izquierda'
        self.rect = self.imagen.get_rect()
        self.rect.x = x
        self.rect.y = y
    def dibujar(self):
        screen.blit(self.imagen, (self.rect.x, self.rect.y))

class Player(Objetos):
    def control(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.velocidad
        if keys[K_s] and self.rect.y < 440:
            self.rect.y += self.velocidad
        if keys[K_a] and self.rect.x > 0:
            self.rect.x -= self.velocidad
        if keys[K_d] and self.x < 640:
            self.rect.x += self.velocidad

class Cyborg(Objetos):
    def control(self):
        if self.rect.x <= 350:
            self.direccion = 'derecha'
        if self.rect.x >= 650:
            self.direccion = 'izquierda' 
        if self.direccion == 'izquierda':
            self.rect.x -= self.velocidad
        else:
            self.rect.x += self.velocidad

class Walls(sprite.Sprite):
    def __init__(self, x, y, weight, height):
        super().__init__()
        self.color = (31, 176, 255)
        self.x = x
        self.y = y
        self.weight = weight
        self.height = height
        self.image = Surface((self.weight, self.height))
        self.image.fill(self.color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def dibujar(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))



Walls1 = Walls(90, 10, 15, 350)
Walls2 = Walls(180, 150, 15, 400)
Walls3 = Walls(180, 150, 100, 15)
hero = Player('hero.png', 0, 0, 10)
cyborg = Cyborg('cyborg.png', 350, 250, 10)

finish = False


while running:
    if finish != True:
        screen.blit(fondo, (0,0))
        hero.dibujar()
        cyborg.dibujar()
        Walls1.dibujar()
        Walls2.dibujar()
        Walls3.dibujar()
        cyborg.control()
        hero.control()
        if sprite.collide_rect(hero, cyborg):
            finish = True
    for vent in event.get():
        if vent.type == QUIT:
            running = False


    (hero.x, hero.y)
    # flip() the display to put your work on screen
    display.update()

    clock.tick(60)  # limits FPS to 60

quit()