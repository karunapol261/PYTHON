#In Python, a class is a blueprint for creating objects. 

class Car:
    luxury="Desire"
    model="Honda"
    def display(self):
        print("mycar luxury is = ",self.luxury)
        print("mycar model is = ",self.model)

mycar=Car() #creation of object
#print("mycar luxury is = ",mycar.display)
mycar.display()
