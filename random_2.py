class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"\nHello, my name is {self.name} and I am {self.age} years old.\n"

#age1 = int(input("Enter your age: "))
#name1 = input("Enter your name: ") + "\n"
#p1 = person(name1, age1)
#print(p1.greet() + "\n")

#age2 = int(input("Enter your age: "))
#name2 = input("Enter your name: ") + "\n"
#p2 = person(name2, age2)
#print(p2.greet() + "\n")
num = int(input("Enter the number of people: "))
for i in range(num):
    age = int(input("Enter your age: "))
    name = input("Enter your name: ") + "\n"
    p = person(name, age)
    print(p.greet() + "\n")

