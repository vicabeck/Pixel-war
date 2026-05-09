from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import  QApplication, QWidget, QPushButton,QLabel, QVBoxLayout, QHBoxLayout, QTextEdit, QListWidget, QLineEdit, QInputDialog

import json


app = QApplication([])
Main_menu = QWidget()
Main_menu.resize(900, 600)
Main_menu.setWindowTitle('Notas')

input_inteligente = QTextEdit()
texto_lista1 = QLabel('Lista de notas')
lista_notas = QListWidget()
crear_nota = QPushButton('Crear nota')
borrar_nota = QPushButton('Eliminar nota')
guardar_nota = QPushButton('Guardar nota')

texto_tag = QLabel('Lista de etiquetas')
lista_tags = QListWidget()
etiqueta_extra = QLineEdit()
etiqueta_extra.setPlaceholderText('Nueva etiqueta...')
crear_tag = QPushButton('Crear etiqueta')
borrartag = QPushButton('Eliminar etiqueta')
guardartag = QPushButton('Guardar etiqueta')

fondo_interfaz = QHBoxLayout()
colI = QVBoxLayout()
colI.addWidget(input_inteligente)
colII = QVBoxLayout()
colII.addWidget(texto_lista1)
colII.addWidget(lista_notas)
fila1 = QHBoxLayout()
fila1.addWidget(crear_nota)
fila1.addWidget(borrar_nota)
colII.addLayout(fila1)
colII.addWidget(guardar_nota)
colII.addWidget(texto_tag)
colII.addWidget(lista_tags)
colII.addWidget(etiqueta_extra)
fila2 = QHBoxLayout()
fila2.addWidget(crear_tag)
fila2.addWidget(borrartag)
colII.addLayout(fila2)
colII.addWidget(guardartag)
fondo_interfaz.addLayout(colI)
fondo_interfaz.addLayout(colII)
Main_menu.setLayout(fondo_interfaz)

def mostrar_nota():
    nota_bienvenido = lista_notas.selectedItems()[0].text()
    print(nota_bienvenido)
    input_inteligente.setText(data[nota_bienvenido]['texto'])
    lista_tags.clear()
    lista_tags.addItems(data[nota_bienvenido]['etiquetas'])

lista_notas.itemClicked.connect(mostrar_nota)

def crearnota():
    titulo, ok = QInputDialog.getText(Main_menu,'añadir nota', 'nombre de la nota')
    if ok == True and titulo != '':
        data[titulo] = {'texto': '', 'etiquetas': []}
        lista_notas.addItem(titulo)
        lista_tags.addItems(data[titulo]['etiquetas'])
        print(data)

crear_nota.clicked.connect(crearnota)

def guardarnota():
    if lista_notas.selectedItems():
        nota_titulo = lista_notas.selectedItems()[0].text()
        data[nota_titulo]['texto'] = input_inteligente.toPlainText()
        with open('notas.json', 'w') as file:
            json.dump(data, file, sort_keys=True)
    else:
        print('no hay notas seleccionadas')

guardar_nota.clicked.connect(guardarnota)

Main_menu.show()
with open ('notas.json', 'r') as file:
    data = json.load(file)
lista_notas.addItems(data)
app.exec()