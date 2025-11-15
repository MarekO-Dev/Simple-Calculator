from PySide6.QtWidgets import (
        QApplication, 
        QMainWindow,
        QWidget,
        QVBoxLayout, 
        QHBoxLayout, 
        QGridLayout)
from PySide6.QtCore import Qt
from calculator.my_widgets.custom_buttons import PushButton

def main() -> None:
    print("Hello from calculator!")
    


    app = QApplication()
    box = QWidget() 
    box.setFixedSize(200, 281)

    box_layout = QGridLayout()
    box_layout.setVerticalSpacing(0)
    box_layout.setHorizontalSpacing(0)
    
    #box_layout.setColumnMinimumWidth(0, 42)
    #iaa
    btn0 = PushButton()
    btn0.setFixedSize(96, 32)
    btn1 = PushButton()
    btn2 = PushButton()
    btn3 = PushButton()
    btn4 = PushButton()
    btn5 = PushButton()
    btn6 = PushButton()
    btn7 = PushButton()
    btn8 = PushButton()
    btn9 = PushButton()
    
    btn0.setText("0") 
    btn1.setText("1")
    btn2.setText("2")
    btn3.setText("3")
    btn4.setText("4")
    btn5.setText("5")
    btn6.setText("6")
    btn7.setText("7")
    btn8.setText("8")
    btn9.setText("9")

    box_layout.addWidget(btn0, 3, 0, 0, 2)
    box_layout.addWidget(btn1, 2, 0)
    box_layout.addWidget(btn2, 2, 1)
    box_layout.addWidget(btn3, 2, 2)
    box_layout.addWidget(btn4, 1, 0)
    box_layout.addWidget(btn5, 1, 1)
    box_layout.addWidget(btn6, 1, 2)
    box_layout.addWidget(btn7, 0, 0)
    box_layout.addWidget(btn8, 0, 1)
    box_layout.addWidget(btn9, 0, 2)


    box.setLayout(box_layout)
    
    main_window = QMainWindow()        
    main_window.setCentralWidget(box) 


    main_window.show()

    app.exec()
