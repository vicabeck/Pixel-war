from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import  QApplication, QWidget, QPushButton,QLabel, QVBoxLayout, QHBoxLayout, QGroupBox, QRadioButton, QButtonGroup
from random import shuffle

app = QApplication([])
Main_menu = QWidget()
Main_menu.resize(400, 200)
Main_menu.setWindowTitle('Memory card')

responder = QPushButton('Responder')
ask = QLabel('¿Qué nacionalidad no exsiste?')

ans1 = QRadioButton('Mexicano')
ans2 = QRadioButton('Chileno')
ans3 = QRadioButton('Alsquense')
ans4 = QRadioButton('canadiense')
group = QGroupBox('respuestas')
qbtngroup = QButtonGroup()
qbtngroup.addButton(ans1)
qbtngroup.addButton(ans2)
qbtngroup.addButton(ans3)
qbtngroup.addButton(ans4)

col1 = QVBoxLayout()
col2 = QVBoxLayout()
fila3 = QHBoxLayout()
global_ = QVBoxLayout()

col1.addWidget(ans1)
col1.addWidget(ans2)
col2.addWidget(ans3)
col2.addWidget(ans4)
fila3.addLayout(col1)
fila3.addLayout(col2)
group.setLayout(fila3)
global_.addWidget(ask)
global_.addWidget(group)
global_.addWidget(responder)
#------------------------------------------------------------------------

anstext = QGroupBox('Resultado #1')
truef = QLabel('Verdadero/Falso')
conrrect_ans = QLabel('no existe la palabra alsquense')
truefal = QVBoxLayout()
truefal.addWidget(truef, alignment=(Qt.AlignLeft|Qt.AlignTop))
truefal.addWidget(conrrect_ans)
anstext.setLayout(truefal)

global_.addWidget(anstext)
anstext.hide()

answers = [ans1, ans2, ans3, ans4]

def radomer(question, rigth_answer, wrong1, wrong2, wrong3):
    shuffle(answers)
    answers[0].setText(rigth_answer)
    answers[1].setText(wrong1)
    answers[2].setText(wrong2)
    answers[3].setText(wrong3)
    



def yes_no ():
    group.hide()
    anstext.show()
    responder.setText('Siguiente pregunta')

def show_quiestion():
    group.show()
    anstext.hide()
    qbtngroup.setExclusive(False)
    ans1.setChecked(False)
    ans2.setChecked(False)
    ans4.setChecked(False)
    ans3.setChecked(False)
    qbtngroup.setExclusive(True)
    responder.setText('Responder')

def window_back():
    if responder.text() == 'Responder' :
        yes_no()
    else:
        show_quiestion()


responder.clicked.connect(window_back)
Main_menu.setLayout(global_)




Main_menu.show()
app.exec()

