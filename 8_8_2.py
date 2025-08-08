'''
Class → A blueprint for creating objects that defines attributes (data) and methods (functions).

Constructor → A special method __init__() in Python that runs automatically when an object is created, used to initialize values.

Object → An instance of a class that contains its own data and can use the class methods.
'''



class Dog():
    species="canine"
    def __init__(self,name,age):
        self.name = name
        self.age = age


    def display(self):
        print(f"welcome, {self.name}, its your b'day and you are of {self.age}")

d1 = Dog("Puppy",2)
d1.display()
