# Class Calci to perform addition using values passed during object creation
class Calci:
    # Constructor method: called automatically when object is created
    def __init__(self, num1, num2):
        self.num1 = num1  # Assign parameter num1 to object variable self.num1
        self.num2 = num2  # Assign parameter num2 to object variable self.num2

    # Method to take input from user (not used in this run, but available)
    def uinput(self):
        self.num1 = float(input("Enter No. 1: "))  # Get first number from user
        self.num2 = float(input("Enter No. 2: "))  # Get second number from user

    # Method to calculate the two numbers and return result
    def add(self):
        return self.num1 + self.num2
    def sub(self):
        return self.num1 - self.num2
    def mul(self):
        return self.num1 * self.num2
    def div(self):
        return self.num1 / self.num2


# ---------- Using Calci class ----------
# Taking input before creating object
num1 = int(input("Enter No. 1: "))
num2 = int(input("Enter No. 2: "))

# Creating object 'sum' and passing numbers to constructor
sum = Calci(num1, num2)

# Calling add() method and printing result
print(f"The Addition of two numbers is: {sum.add()}")
print(f"The Subtraction of two numbers is: {sum.sub()}")
print(f"The Multiplication of two numbers is: {sum.mul()}")
print(f"The Division of two numbers is: {sum.div()}")


# ---------- Second Class: UCalci ----------
# This class takes input inside the method (not via constructor)
class UCalci:
    
    # Method to take two numbers from user
    def uinput(self):
        self.num3 = float(input("Enter No. 3: "))  # First number
        self.num4 = float(input("Enter No. 4: "))  # Second number

    # Method to add the two numbers and return result
    def add(self):
        return self.num3 + self.num4


# Creating object 'sum2'
sum2 = UCalci()

# Calling uinput() to take numbers from user
sum2.uinput()

# Printing the sum of the two numbers
print(f"The Addition of two numbers is: {sum2.add()}")
