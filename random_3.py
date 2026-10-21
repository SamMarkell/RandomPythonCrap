class calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            raise ValueError("Cannot divide by zero")

Calc = calculator()
input1 = int(input("Enter the first value: "))
input2 = int(input("Enter the second value: "))

print("Addition: " + str(Calc.add(input1, input2)))
print("Subtraction: " + str(Calc.subtract(input1, input2)))
print("Multiplication: " + str(Calc.multiply(input1, input2)))
print("Division: " + str(Calc.divide(input1, input2)))