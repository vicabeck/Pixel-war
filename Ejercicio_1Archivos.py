with open('Ejercicio_1_archivos.txt', 'r') as file:
    poema = file.read()
    print(poema)

poema_ = input('Cual es el autor del texto?')

with open('Ejercicio_1_archivos.txt', 'a') as file:
    file.write('\n(' + poema_ + ')')
