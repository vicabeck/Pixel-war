from PIL import Image, ImageFilter

class Datos_archivo():
    def __init__(self, nombre):
        self.nombre = nombre
        self.original = None
        self.lista_cambios = []
    def open(self):
        try:
            self.original = Image.open(self.nombre)
        except:
            print('No se puede abrir la imagen')
    def cambios(self):
        gris = self.original.convert('L')
        self.lista_cambios.append(gris)
    def girar(self):
        rotada = self.original.transpose(Image.ROTATE_90)
        self.lista_cambios.append(rotada)

bill_enojado = Datos_archivo('bill_enojado.webp')
bill_enojado.open()
bill_enojado.cambios()
bill_enojado.girar()

bill_enojado.lista_cambios[1
].show()