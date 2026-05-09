class Boton():
    def __init__(self, text_button, x, y ):
        self.button = text_button
        self.x = x
        self.y = y
        self.visibilidad = True
    def hide(self):
        self.visibilidad = False
        print(self.button, 'Esta oculto')
    def show(self):
        self.visibilidad = True

boton = Boton('Boton', 100, 100)
boton.hide()
        
