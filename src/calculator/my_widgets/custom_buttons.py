from PySide6.QtWidgets import QPushButton, QWidget


class PushButton(QPushButton):
  def __init__(self):
    super().__init__()

    self.setFixedSize(32, 32) 
