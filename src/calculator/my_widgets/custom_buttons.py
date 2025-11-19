from PySide6.QtWidgets import QPushButton
from calculator.core import Solver
from typing import Final, Dict

BUTTONS_LIST: Final[Dict[str, Dict[str, str | int]]] = {
    "Zero": {"str_repr": "0", "y_start": 5, "x_start": 1, "y_end": 1, "x_end": 1},
    "One": {"str_repr": "1", "y_start": 4, "x_start": 0, "y_end": 1, "x_end": 1},
    "Two": {"str_repr": "2", "y_start": 4, "x_start": 1, "y_end": 1, "x_end": 1},
    "Three": {"str_repr": "3", "y_start": 4, "x_start": 2, "y_end": 1, "x_end": 1},
    "Four": {"str_repr": "4", "y_start": 3, "x_start": 0, "y_end": 1, "x_end": 1},
    "Five": {"str_repr": "5", "y_start": 3, "x_start": 1, "y_end": 1, "x_end": 1},
    "Six": {"str_repr": "6", "y_start": 3, "x_start": 2, "y_end": 1, "x_end": 1},
    "Seven": {"str_repr": "7", "y_start": 2, "x_start": 0, "y_end": 1, "x_end": 1},
    "Eight": {"str_repr": "8", "y_start": 2, "x_start": 1, "y_end": 1, "x_end": 1},
    "Nine": {"str_repr": "9", "y_start": 2, "x_start": 2, "y_end": 1, "x_end": 1},
    "Dot": {"str_repr": ".", "y_start": 5, "x_start": 0, "y_end": 1, "x_end": 1},
    "Equal": {"str_repr": "=", "y_start": 5, "x_start": 2, "y_end": 1, "x_end": 1},
    "Plus": {"str_repr": "+", "y_start": 2, "x_start": 3, "y_end": 1, "x_end": 1},
    "Minus": {"str_repr": "-", "y_start": 3, "x_start": 3, "y_end": 1, "x_end": 1},
    "Multiply": {"str_repr": "*", "y_start": 4, "x_start": 3, "y_end": 1, "x_end": 1},
    "Divide": {"str_repr": "/", "y_start": 5, "x_start": 3, "y_end": 1, "x_end": 1},
    "Clear": {"str_repr": "AC", "y_start": 1, "x_start": 3, "y_end": 1, "x_end": 1},
    "LBracket": {"str_repr": "(", "y_start": 1, "x_start": 0, "y_end": 1, "x_end": 1},
    "RBracket": {"str_repr": ")", "y_start": 1, "x_start": 1, "y_end": 1, "x_end": 1}
}
class PushButton(QPushButton):
    instances = 0

    @classmethod
    def counter(cls):
        cls.instances += 1

    def __init__(self, name):
        super().__init__()

        self._target = None
        self._solver_instance = None
        self._name = name
        self._str_repr = ""
        self.setFixedSize(32, 32)
        self.pressed.connect(self.on_click)

        PushButton.counter()


    def on_click(self):
        print(f"Clicked {self.name} and str repr {self.str_repr}")
        clear_screen = self._target.setText
        
        if self._target.next_action_clear:
            clear_screen("")
            self._target.next_action_clear = False

        if self.str_repr in "AC":

            print("AC pressed - clearing screen...")

            
            clear_screen("")

        elif self.str_repr in "=":
            self._target.next_action_clear = True 
            try:
                if self._target.text()[0] in "0":
                    self._target.setText("")
                    return 
                self._solver_instance.solve(self._target.text())
            except IndexError:
                # There is just nothing there

                # Later maybe some hint popup
                print("Empty")
            except SyntaxError:

                print("Invalid expression - clearing screen...")

                self._target.setText("")
            except ZeroDivisionError:

                print("You cant divide by 0 - clearing screen...")

                self._target.setText("")
        else:

            self._target.setText(self._target.text() + self.str_repr)
    

        
    @property
    def name(self):
        """The name property."""
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @name.getter
    def name(self):
        return self._name

    @property
    def str_repr(self):
        """The num_str_repr property."""
        return self.str_repr
    @str_repr.setter
    def str_repr(self, value):
        self._str_repr = value

    @str_repr.getter
    def str_repr(self):
        return self._str_repr
