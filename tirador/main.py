from pygame import *
from random import randint


# pygame setup
init()
screen = display.set_mode((700, 500))
display.set_caption('tirador')
clock = time.Clock()
running = True
fondo = transform.scale(image.load(r'C:\Users\Vic\Documents\PyQt5\tirador\galaxy.jpg'), (700, 500))
perdidos = 0 
matados = 0
velocidad_1 = 1
rocket_images = [r'C:\Users\Vic\Documents\PyQt5\tirador\rocket1.png', 
        r'C:\Users\Vic\Documents\PyQt5\tirador\rocket_2.png',
        r'C:\Users\Vic\Documents\PyQt5\tirador\rocket_3.png',
        r'C:\Users\Vic\Documents\PyQt5\tirador\rocket4.png']

mixer.init()
#mixer.music.load(r'C:\Users\Vic\Documents\PyQt5\tirador\space.ogg')
#mixer.music.play()
fire = mixer.Sound(r'C:\Users\Vic\Documents\PyQt5\tirador\fire.ogg')




class GameSprite(sprite.Sprite):
    def __init__(self, imagen, x, y, velocidad, scale):
        super().__init__()
        self.images = [transform.scale(image.load(img), scale) 
                    for img in rocket_images] 
        self.damage = 0 
        self.image = transform.scale(image.load(imagen), scale)
        self.velocidad = velocidad
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def dibujar(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def movimiento(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x >= 0:
            self.rect.x -= self.velocidad
        if keys[K_d] and self.rect.x <= 699:
            self.rect.x += self.velocidad
    def disparo(self):
        bala = Bullet(r'C:\Users\Vic\Documents\PyQt5\tirador\bullet.png', self.rect.centerx, self.rect.top, 15, (15, 20))
        bullets.add(bala)
    def set_image(self):
        self.image = self.images[self.damage]



class Enemy(GameSprite):
    def movimiento(self):
        self.rect.y += self.velocidad
        global perdidos
        if self.rect.y >= 500:
            self.rect.y = 0
            self.rect.x = randint(5, 695)
            perdidos += 1
            self.velocidad = randint(2, 6)

class Bullet(GameSprite):
    def movimiento(self):
        self.rect.y -= self.velocidad
        if self.rect.y <= 0:
            self.kill()


rocket = Player(r'C:\Users\Vic\Documents\PyQt5\tirador\rocket1.png', 350, 410, 10, (80, 100))
rocket.set_image()
finish = False
ovnis = sprite.Group()
for i in range(5):
    ovni = Enemy(r'C:\Users\Vic\Documents\PyQt5\tirador\ufo.png', randint(5, 655), randint(0, 50), velocidad_1, (randint(30, 50), randint(30,50)))
    ovnis.add(ovni)
bullets = sprite.Group()



font.init()
font1 = font.Font(None, 50)
font2 = font.SysFont('Blackadder ITC', 100)
font3 = font.SysFont('Algerian', 100)
textog = font2.render('GANASTE', True, (0, 209, 61))
textop = font3.render('PERDISTE', True, (133, 24, 3))


while running:
    for vent in event.get():
        if vent.type == QUIT:
            running = False
        elif vent.type == KEYDOWN:
            if vent.key == K_SPACE:
                rocket.disparo()
                fire.play()
    if finish != True:
        screen.blit(fondo, (0, 0))
        rocket.dibujar()
        rocket.movimiento()
        ovnis.draw(screen)
        bullets.draw(screen)
        for i in bullets:
            i.movimiento()
        for i in ovnis:
            i.movimiento()
        textofinal = font1.render('fallo:' +str(perdidos), 1, (255, 255, 255)) 
        screen.blit(textofinal, (15, 15))
        textomatado = font1.render('matados:' +str(matados), 1, (255, 255, 255)) 
        screen.blit(textomatado, (460, 15))
        colisiones = sprite.groupcollide(
            ovnis, bullets, True, True
        )
        for i in colisiones:
            matados += 1
            velocidad_1 += 0.2
            ovni = Enemy(r'C:\Users\Vic\Documents\PyQt5\tirador\ufo.png', randint(5, 655), randint(0, 50), velocidad_1, (randint(30, 50), randint(30,50)))
            ovnis.add(ovni)
        if perdidos == 3 or sprite.spritecollide(rocket, ovnis, False):
            screen.blit(textop, (50, 250))
            rocket.damage += 1
            rocket.set_image()
        if matados == 15:
            screen.blit(textog, (150, 250))
            finish = True
        #print(rocket.rect.x)

    # flip() the display to put your work on screen
    display.update()

    clock.tick(60)  # limits FPS to 60

quit()