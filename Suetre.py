from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import  QApplication, QWidget, QPushButton,QLabel, QVBoxLayout
app = QApplication([])
Main_menu = QWidget()
Main_menu.resize(400, 200)
Main_menu.setWindowTitle('Tu suerte!')
click = QLabel('Haz click para conocer el ganador')
misterio = QLabel('¿')
botton = QPushButton('GENERAR') 
cjaita1 = QVBoxLayout()
cjaita1.addWidget(click, alignment=Qt.AlignCenter)
cjaita1.addWidget(misterio, alignment=Qt.AlignCenter)
cjaita1.addWidget(botton, alignment=Qt.AlignCenter)
Main_menu.setLayout(cjaita1)
def show_winner():
    misterio.setText('57')



botton.clicked.connect(show_winner)
Main_menu.show()
app.exec()
