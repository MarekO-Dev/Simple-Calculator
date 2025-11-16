from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QMainWindow
from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QGridLayout
from PySide6.QtCore import Qt
from calculator.my_widgets.custom_buttons import PushButton
from calculator.my_widgets.custom_labels import Label
from calculator.core import Solver
from typing import Final

OBJECT_INSTANCE: Final = 1
solver = Solver()

def _init_labels():
    screen = Label()

    print(f"Instantiated labels: {Label.instances}")

    return screen


def _init_buttons(box_layout):
    
    # New button instances in a dictionary
    
    btns = {
            "btn0": PushButton("Zero"),
            "btn1": PushButton("One"),
            "btn2": PushButton("Two"),
            "btn3": PushButton("Three"),
            "btn4": PushButton("Four"),
            "btn5": PushButton("Five"),
            "btn6": PushButton("Six"),
            "btn7": PushButton("Seven"),
            "btn8": PushButton("Eight"),
            "btn9": PushButton("Nine"),
            "btn_dot": PushButton("Dot"),
            "btn_equal": PushButton("Equal"),
            "btn_plus": PushButton("Plus"),
            "btn_minus": PushButton("Minus"),
            "btn_multiply": PushButton("Multiply"),
            "btn_divide": PushButton("Divide"),
            "btn_ac": PushButton("Clear"),
            "btn_lb": PushButton("LBracket"),
            "btn_rb": PushButton("RBracket")

            }
    
    # Set specific button initial defaults
    print(f"Instantiated pushbuttons: {PushButton.instances}")

    return btns

def main() -> None:

    app = QApplication()
    box = QWidget()
    # box.setFixedSize(200, 281)
    box_layout = QGridLayout()

    scr = _init_labels()
    scr.setFixedHeight(60)
    
    btns = _init_buttons(box_layout)
    btns_items = list(btns.items())

    #print(btns_items)
    for button in btns_items:
        button[1].setText(button[1]._num_str_repr)
    
        button[1]._target = scr

    box_layout.addWidget(scr, 0, 0, 1, 6)
    
    # Add Widgets to box_layout


    # 0 ... 9
    box_layout.addWidget(btns_items[0][OBJECT_INSTANCE], 5, 1, 1, 1)
    box_layout.addWidget(btns_items[1][OBJECT_INSTANCE], 4, 0)
    box_layout.addWidget(btns_items[2][OBJECT_INSTANCE], 4, 1)
    box_layout.addWidget(btns_items[3][OBJECT_INSTANCE], 4, 2)
    box_layout.addWidget(btns_items[4][OBJECT_INSTANCE], 3, 0)
    box_layout.addWidget(btns_items[5][OBJECT_INSTANCE], 3, 1)
    box_layout.addWidget(btns_items[6][OBJECT_INSTANCE], 3, 2)
    box_layout.addWidget(btns_items[7][OBJECT_INSTANCE], 2, 0)
    box_layout.addWidget(btns_items[8][OBJECT_INSTANCE], 2, 1)
    box_layout.addWidget(btns_items[9][OBJECT_INSTANCE], 2, 2)
    # .
    box_layout.addWidget(btns_items[10][OBJECT_INSTANCE], 5, 2, 1, 1)
    # =
    box_layout.addWidget(btns_items[11][OBJECT_INSTANCE], 4, 4, 2, 2)
    # +
    box_layout.addWidget(btns_items[12][OBJECT_INSTANCE], 3, 4)
    # -
    box_layout.addWidget(btns_items[13][OBJECT_INSTANCE], 3, 5)
    # *
    box_layout.addWidget(btns_items[14][OBJECT_INSTANCE], 2, 4)
    # Divide  
    box_layout.addWidget(btns_items[15][OBJECT_INSTANCE], 2, 5)
    # AC 
    box_layout.addWidget(btns_items[16][OBJECT_INSTANCE], 1, 0)
    # L(
    box_layout.addWidget(btns_items[17][OBJECT_INSTANCE], 1, 4)
    # R)
    box_layout.addWidget(btns_items[18][OBJECT_INSTANCE], 1, 5)

    box_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

    box.setLayout(box_layout)


    main_window = QMainWindow()
    main_window.setWindowTitle("Mareks Calculator")
    main_window.setCentralWidget(box)

    main_window.show()

    app.exec()

if __name__ == "__main__":
    
    main()
