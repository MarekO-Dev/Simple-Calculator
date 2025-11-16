from PySide6.QtWidgets import QLabel


class Label(QLabel):
    def __init__(self):
        super().__init__()
        
        self.setText("gadsg")
        self.setStyleSheet("border: 1px dotted #0f0;")
