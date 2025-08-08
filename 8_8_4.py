class BankAc:
    def __init__(self,acname,iniamt):
        self.bal=iniamt
        self.name = acname
        print(f"Account:{self.name}\n Balance:{self.bal:.2f}\n")
    
    def getbal(self):
        print(f"Account:{self.name}\n Balance:{self.bal:.2f}\n")

    def deposite(self,amt):
        self.bal = self.bal + amt
        print("Deposite amount succesfully")
        self.getbal()

    def withdraw(self, amt):
        self.bal = self.bal - amt
        print(f"Amt withdrwan Succesfully {amt}, \n your balnace is: {self.bal}\n")


myacc = BankAc("Karuna", 100)
myacc.deposite(50)
myacc.withdraw(40)
