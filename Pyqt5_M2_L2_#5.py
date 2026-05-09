from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import  QApplication, QWidget, QPushButton,QLabel, QVBoxLayout, QHBoxLayout, QMessageBox, QRadioButton

app = QApplication([])
Main_menu = QWidget()
Main_menu.resize(400, 200)
Main_menu.setWindowTitle('Competición de Crazy People')

quetion = QLabel('¿En que año rebicibieron su placa dorada?')
ans1 = QRadioButton('2000')
ans2 = QRadioButton('2005')
ans3 = QRadioButton('2015')
ans4 = QRadioButton('2020')

columna1 = QVBoxLayout()
columna2 = QVBoxLayout()
fila1 = QHBoxLayout()
columna1.addWidget(ans1, alignment=Qt.AlignCenter)
columna1.addWidget(ans3, alignment=Qt.AlignCenter)
columna2.addWidget(ans2, alignment=Qt.AlignCenter)
columna2.addWidget(ans4, alignment=Qt.AlignCenter)
fila1.addLayout(columna1)
fila1.addLayout(columna2)

def answer():
    answer_1 = QMessageBox()
    answer_1.setText('GANASTE')
    answer_1.exec()
ans3.clicked.connect(answer)

Main_menu.setLayout(fila1)
Main_menu.show()
app.exec()
