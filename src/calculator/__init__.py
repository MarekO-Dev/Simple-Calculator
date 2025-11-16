from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QMainWindow
from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QGridLayout
from PySide6.QtCore import Qt
from calculator.my_widgets.custom_buttons import PushButton
from calculator.my_widgets.custom_labels import Label


def _init_labels():
    screen = Label()

    return screen


def _init_buttons(box_layout):
    btn0 = PushButton("Zero")  # Create new PushButton instance
    btn0.setFixedSize(70, 32)
    btn1 = PushButton("One")
    btn2 = PushButton("Two")
    btn3 = PushButton("Three")
    btn4 = PushButton("Four")
    btn5 = PushButton("Five")
    btn6 = PushButton("Six")
    btn7 = PushButton("Seven")      
    btn8 = PushButton("Eight")
    btn9 = PushButton("Nine")

    btn_dot = PushButton("Dot")
    btn_equal = PushButton("Equal")
    btn_plus = PushButton("Plus")
    btn_minus = PushButton("Minus")
    btn_multiply = PushButton("Multiply")
    btn_divide = PushButton("Divide")

    # return as Tuple as we dont want to modify

    return (btn0, btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9, btn_dot, btn_equal, btn_plus, btn_minus, btn_multiply, btn_divide)


def main() -> None:
    print("Hello from calculator!")

    app = QApplication()
    box = QWidget()
    # box.setFixedSize(200, 281)
    box_layout = QGridLayout()

    scr = _init_labels()
    btns = _init_buttons(box_layout)

    for button in btns:
        button.setText(button._num_str_repr)
    
        button._target = scr

    box_layout.addWidget(scr, 0, 0, 1, 4)
    
    box_layout.addWidget(btns[0], 4, 0, 1, 3)
    box_layout.addWidget(btns[1], 3, 0)
    box_layout.addWidget(btns[2], 3, 1)
    box_layout.addWidget(btns[3], 3, 2)
    box_layout.addWidget(btns[4], 2, 0)
    box_layout.addWidget(btns[5], 2, 1)
    box_layout.addWidget(btns[6], 2, 2)
    box_layout.addWidget(btns[7], 1, 0)
    box_layout.addWidget(btns[8], 1, 1)
    box_layout.addWidget(btns[9], 1, 2)
    box_layout.addWidget(btns[10], 4, 2, 1, 1)
    box_layout.addWidget(btns[11])
    box_layout.addWidget(btns[12])
    box_layout.addWidget(btns[13])
    box_layout.addWidget(btns[14])
    box_layout.addWidget(btns[15])

    box_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

    box.setLayout(box_layout)

    main_window = QMainWindow()
    main_window.setCentralWidget(box)

    main_window.show()

    app.exec()
