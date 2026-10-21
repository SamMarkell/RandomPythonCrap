class I:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def get_value(self):
        return self.value

I = I()
I.value = int(input("Enter a value: "))
def multiply(factor):
    I.value = I.value * factor
    return I.value

multiplier = int(input("Enter a multiplier: "))

multiply(multiplier)
print("The result is:", I.get_value())