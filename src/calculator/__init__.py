from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QMainWindow
from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QGridLayout
from PySide6.QtCore import Qt
from calculator.my_widgets.custom_buttons import PushButton, BUTTONS_LIST
from calculator.my_widgets.custom_labels import Label
from calculator.core import Solver, Parser
from typing import Final, Dict

OBJECT_INSTANCE: Final = 1

LABEL_LIST: Final[Dict[str, Dict[str, str | int]]] = {
        "Screen":{"str_repr": "Screen", "y_start": 0, "x_start": 0, "y_end": 1, "x_end": 1}
}


solver = Solver()
parser = Parser()
print(solver.solve("(10 + 2) * 3"))
class Spawner:
    labels = []
    buttons = []

    @classmethod
    def spawn_pushbuttons(cls):
        for button_name, opts in BUTTONS_LIST.items():
            
            new_button = PushButton(button_name)
            new_button.setText(opts["str_repr"])
            new_button.str_repr = opts["str_repr"]
            new_button._target = cls.labels[0]
            solver._target = cls.labels[0]
            new_button._solver_instance = solver
            
            cls.buttons.append(new_button)

    @classmethod
    def spawn_labels(cls):
        for label_name in LABEL_LIST:
            cls.labels.append(Label(label_name))


def main() -> None:
    app = QApplication()
    box = QWidget()
    # box.setFixedSize(200, 281)
    box_layout = QGridLayout()

    # create pushbuttons
    Spawner.spawn_labels()
    Spawner.spawn_pushbuttons()

    box_layout.addWidget(Spawner.labels[0], 0, 0, 1, 6)

    # Add Widgets to box_layout

    # 0 ... 9
    for button in Spawner.buttons:
        
        opts = BUTTONS_LIST[button.name]

        box_layout.addWidget(button, opts["y_start"], opts["x_start"], opts["y_end"], opts["x_end"])
    # box_layout.addWidget(btns_items[0][OBJECT_INSTANCE], 5, 1, 1, 1)
    # box_layout.addWidget(btns_items[1][OBJECT_INSTANCE], 4, 0)
    # box_layout.addWidget(btns_items[2][OBJECT_INSTANCE], 4, 1)
    # box_layout.addWidget(btns_items[3][OBJECT_INSTANCE], 4, 2)
    # box_layout.addWidget(btns_items[4][OBJECT_INSTANCE], 3, 0)
    # box_layout.addWidget(btns_items[5][OBJECT_INSTANCE], 3, 1)
    # box_layout.addWidget(btns_items[6][OBJECT_INSTANCE], 3, 2)
    # box_layout.addWidget(btns_items[7][OBJECT_INSTANCE], 2, 0)
    # box_layout.addWidget(btns_items[8][OBJECT_INSTANCE], 2, 1)
    ##box_layout.addWidget(btns_items[9][OBJECT_INSTANCE], 2, 2)
    ## .
    # box_layout.addWidget(btns_items[10][OBJECT_INSTANCE], 5, 2, 1, 1)
    # =
    # box_layout.addWidget(btns_items[11][OBJECT_INSTANCE], 4, 4, 2, 2)
    # +
    # box_layout.addWidget(btns_items[12][OBJECT_INSTANCE], 3, 4)
    # -
    # box_layout.addWidget(btns_items[13][OBJECT_INSTANCE], 3, 5)
    # *
    # box_layout.addWidget(btns_items[14][OBJECT_INSTANCE], 2, 4)
    # Divide
    # box_layout.addWidget(btns_items[15][OBJECT_INSTANCE], 2, 5)
    # AC
    # box_layout.addWidget(btns_items[16][OBJECT_INSTANCE], 1, 0)
    # L(
    # box_layout.addWidget(btns_items[17][OBJECT_INSTANCE], 1, 4)
    # R)
    # box_layout.addWidget(btns_items[18][OBJECT_INSTANCE], 1, 5)

    box_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

    box.setLayout(box_layout)

    main_window = QMainWindow()
    main_window.setWindowTitle("Mareks Calculator")
    main_window.setCentralWidget(box)

    main_window.show()

    app.exec()


if __name__ == "__main__":
    main()
