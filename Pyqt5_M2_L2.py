class Widget():
    def __init__(self, tag_text, x, y):
        self.tag_text = tag_text
        self.x = x
        self.y = y
    def show_info(self):
        print(self.tag_text, self.x, self.y)


class Button(Widget):
    def __init__(self, tag_text, x, y, state):
        self.state = state
        super().__init__(tag_text, x, y)
    def click(self):
        self.state = True
        print('Registrado')

buttom = Button('REGITRARSE', 200, 200, False)

buttom.click()
buttom.show_info()