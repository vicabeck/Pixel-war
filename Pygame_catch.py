# Example file showing a basic "game loop"
from pygame import *

# pygame setup
init()
screen = display.set_mode((700, 500))
display.set_caption('Catch')
clock = time.Clock()
running = True
fondo = transform.scale(image.load('snowy_bakground.jpg'), (700, 500))
personaje = transform.scale(image.load('Bill_cypher.jpeg'), (50, 70))
x1 = 25
y1 = 25



while running:
    for vent in event.get():
        if vent.type == QUIT:
            running = False
    screen.blit(fondo, (0,0))
    screen.blit(personaje, (x1,y1))
    keys = key.get_pressed()
    if keys[K_w] and y1 < 499:
        y1 -= 10
    if keys[K_d] and x1 < 699:
        x1 += 10
    if keys[K_a] and x1 < 699:
        x1 -= 10
    if keys[K_s] and y1 < 499:
        y1 += 10
    # flip() the display to put your work on screen
    display.update()

    clock.tick(60)  # limits FPS to 60

quit()

