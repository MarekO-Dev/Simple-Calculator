from PySide6.QtWidgets import QLabel


class Label(QLabel):
    instances = 0

    @classmethod
    def counter(cls):
        cls.instances += 1

    def __init__(self, name):
        super().__init__()

        self.setText("")
        self.setStyleSheet("border: 1px solid #000;")
        self.next_action_clear = False
        Label.counter()
