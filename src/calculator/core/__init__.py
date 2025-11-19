class Solver:

    def __init__(self):
        
        self.equation: list = [] 
        self._target = None
    
    
    def solve(self, ex):
        solution = eval(ex)
        if self._target is not None:

            self._target.setText(str(solution))
        return eval(ex)

class Parser:

    def __init__(self):

        self.raw_equation: str = "" 

    def parse(self):

        pass        
