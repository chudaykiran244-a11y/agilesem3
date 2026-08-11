from abc import ABC , abstractmethod 
# Base abstract class (Abstraction)
class Operation (ABC):
    @abstractmethod 
    def execute (self, a,b):
        pass 
# Individual operation classes(srp applied)
class Add(Operation):
    def execute (self, a,b):
        return a+b 
class subtract(Operation):
    def execute(self, a,b):
        return a-b 
class multiply (Operation):
    def execute(self, a,b):
        return a*b 
class divide(Operation):
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Division by zero!")
        return a/b
# Calculator uses composition (open / close principle)
class Calculator:
    def __init__(self, operation: Operation):
        self.Operation = operation
    def calculate(self, a,b):
        return self.Operation.execute(a,b)
#Example usage 
if __name__ == "__main__":
    add_calc = Calculator(Add())
    print("10+5 = ", add_calc.calculate(10,5))
    subtract_calc = Calculator(subtract())
    print("10-5 =", subtract_calc.calculate(10,5))
    multiply_calc = Calculator(multiply())
    print("10*5 = ", multiply_calc.calculate(10,5))
    divide_calc = Calculator(divide())
    print("10/5 = ",divide_calc.calculate(10,5))