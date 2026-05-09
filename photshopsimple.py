from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import  QApplication, QWidget, QPushButton,QLabel, QVBoxLayout, QHBoxLayout, QListWidget, QFileDialog
import os
from PIL import Image, ImageFilter
from PyQt5.QtGui import QPixmap

app = QApplication([])
Main_menu = QWidget()
Main_menu.resize(700, 500)
Main_menu.setWindowTitle('Photoshop')


carpeta_btn = QPushButton('Carpeta')
lista_archivos = QListWidget()
texto_imagen = QLabel('Imagen')

botonizq = QPushButton('a')
botondercha = QPushButton('Rotar')
botonnit = QPushButton('Líneas')
botonbn = QPushButton('B/N')
botonesp = QPushButton('Espejo')

main_box = QHBoxLayout()
col1 = QVBoxLayout()
col1.addWidget(carpeta_btn)
col1.addWidget(lista_archivos)
col2 = QVBoxLayout()
col2.addWidget(texto_imagen)
botones = QHBoxLayout()
botones.addWidget(botonizq)
botones.addWidget(botondercha)
botones.addWidget(botonnit)
botones.addWidget(botonesp)
botones.addWidget(botonbn)
col2.addLayout(botones)
main_box.addLayout(col1, 20)
main_box.addLayout(col2, 80)
Main_menu.setLayout(main_box)

ruta = './'

def chooseworkdir():
    global ruta
    ruta = QFileDialog.getExistingDirectory()

def filtro(archivos, extensioes):
    filter = []
    for archivo in archivos:
        for extension in extensioes:
            if archivo.endswith(extension):
                filter.append(archivo)
    return filter


def sumbit ():
    permitas_ext = ['.jpg', '.webp', '.png', '.gif']
    chooseworkdir()
    archivos_sinfiltrar = os.listdir(ruta)
    archivos_ok = filtro(archivos_sinfiltrar, permitas_ext)
    lista_archivos.clear()
    for archivo in archivos_ok:
        lista_archivos.addItem(archivo)

carpeta_btn.clicked.connect(sumbit)

class Image_processor():
    def __init__(self):
        self.rutamodifcada = 'carpetamodificada/'
        self.imagen = None
        self.nombrearchivo = None
        self.dir = './'
    def load_image(self, dir, nombrearchivo):
        self.dir = dir
        self.nombrearchivo = nombrearchivo
        rutacom = os.path.join(dir, nombrearchivo)
        self.imagen = Image.open(rutacom)
    def showimage(self, path):
        texto_imagen.hide()
        mapa_pixel = QPixmap(path)
        anchotxtimagen = texto_imagen.width()
        largotxtimagen = texto_imagen.height()
        mapa_pixel = mapa_pixel.scaled(anchotxtimagen, largotxtimagen, Qt.KeepAspectRatio)
        texto_imagen.setPixmap(mapa_pixel)
        texto_imagen.show()
    def save_image(self):
        ruta = os.path.join(self.dir, self.rutamodifcada)
        if not(os.path.exists(ruta) or os.path.isdir(ruta)):
            os.mkdir(ruta)
        rutarchivo = os.path.join(ruta, self.nombrearchivo)
        self.imagen.save(rutarchivo)
    def blne(self):
        self.imagen = self.imagen.convert('L')
        self.save_image()
        rutaimagnmo = os.path.join(self.dir, self.rutamodifcada, self.nombrearchivo)
        self.showimage(rutaimagnmo)
    def girar(self):
        self.imagen = self.imagen.transpose(Image.ROTATE_180)
        self.save_image()
        rutaimagno = os.path.join(self.dir, self.rutamodifcada, self.nombrearchivo)
        self.showimage(rutaimagno)
    def linea(self):
        self.imagen = self.imagen.filter(ImageFilter.EMBOSS)
        self.save_image()
        rutaimagno = os.path.join(self.dir, self.rutamodifcada, self.nombrearchivo)
        self.showimage(rutaimagno)
    def a(self):
        self.imagen = self.imagen.filter(ImageFilter.EDGE_ENHANCE_MORE)
        self.save_image()
        rutaimagno = os.path.join(self.dir, self.rutamodifcada, self.nombrearchivo)
        self.showimage(rutaimagno)



workimage = Image_processor()



def showchoosenimage():
    if lista_archivos.currentRow()>=0:
        filename = lista_archivos.currentItem().text()
        workimage.load_image(ruta, filename)
        Image_pad = os.path.join(workimage.dir, workimage.nombrearchivo)
        workimage.showimage(Image_pad)

lista_archivos.currentRowChanged.connect(showchoosenimage)

botonbn.clicked.connect(workimage.blne)
botondercha.clicked.connect(workimage.girar)
botonnit.clicked.connect(workimage.linea)
botonizq.clicked.connect(workimage.a)

Main_menu.show()
app.exec()
