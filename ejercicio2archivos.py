class Pupil():
    def __init__(self, apellidos, nombre, calificacion):
        self.apellido = apellidos
        self.nombre = nombre
        self.calificacion = calificacion


Pupils = []

with open('Ejercicio_2_archivos.txt', 'r') as file:
    for line in file:
        alumnos = line.split(' ')
        alumno_ = Pupil(alumnos[1], alumnos[0], int(alumnos[2]))
        if alumno_.calificacion == 5:
            Pupils.append(alumno_.nombre)

print(Pupils)

promedio = []
with open('Ejercicio_2_archivos.txt', 'r') as file:
    for line in file:
        alumnos = line.split(' ')
        promedio.append(int(alumnos[2]))

def promedios_ (lista):
    sumas = 0 
    for calificacion in promedio:
        sumas += calificacion
    resultado = sumas / len(promedio)
    return resultado

print(promedios_(promedio))