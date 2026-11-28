from src.ui.button import Button
from src.ui.background import Background
from src.core.window import width, height
from src.ui.title import Title

class Playing:
    def __init__(self):
        self.background = Background('assets/sprites/backgrounds/bg_menu.png')
        self.title = Title('assets/sprites/title/TOPURAK.png', width / 2, height * 0.16)
        self.buttons = {
            'new game': Button('assets/sprites/buttons/new game.png', width / 2, height * 0.50),
            'continue': Button('assets/sprites/buttons/continue.png', width / 2, height * 0.68),
            'back': Button('assets/sprites/buttons/back.png', width / 2, height * 0.86)
        }


    def draw(self):
        self.background.draw()
        self.title.draw()
        for button in self.buttons.values():
            button.draw()

    def check_click(self, event):
        for name ,button in self.buttons.items():
            if button.click(event):
                print(f'Нажата кнопка: {name}')
                return name
        return None