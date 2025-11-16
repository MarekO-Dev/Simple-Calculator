from PySide6.QtWidgets import QPushButton
from typing import Optional
number_in_str = {
    "Zero": "0",
    "One": "1",
"Two": "2",
    "Three": "3",
    "Four": "4",
    "Five": "5",
    "Six": "6",
    "Seven": "7",
    "Eight": "8",
    "Nine": "9",
    "Dot": ".",
    "Equal": "=",
    "Plus": "+",
    "Minus": "-",
    "Multiply": "*",
    "Divide": "/",
    "Clear": "AC",
    "LBracket": "(",
    "RBracket": ")"
}


class PushButton(QPushButton):
    instances = 0
    
    @classmethod
    def counter(cls):
        cls.instances += 1

    def __init__(self, name):
        super().__init__()
        
        self._target = None
        self._name = name
        self._num_str_repr = number_in_str[self.name]
        self.setFixedSize(32, 32)
        self.pressed.connect(self.on_click)
        
        PushButton.counter()

        if self.num_str_repr == "=":
            self.setFixedSize(70, 70)
        

    def on_click(self):
        print(f"Clicked {self.name} and number is {self._num_str_repr}")

        if self.num_str_repr not in "=.AC":
            self._target.setText(self._target.text() + self.num_str_repr)
        elif self.num_str_repr in "AC":
            pass
        elif self.num_str_repr in ".":
            dot = self.num_str_repr

            if dot in self._target.text() or self._target.text() == "":
                pass
            else:

                self._target.setText(self._target.text() + dot)
        else:
            print("wtfd")

        return (True, self.num_str_repr)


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
    def num_str_repr(self):
        """The num_str_repr property."""
        return self._num_str_repr

    @num_str_repr.getter
    def num_str_repr(self):
        return self._num_str_repr
