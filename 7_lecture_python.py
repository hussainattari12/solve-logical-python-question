class Rectangle:
    def __init__(self,len,width):
        self.len = len
        self.width = width

    def perimeter(self):
        return 2 *(self.len + self.width)

    def Area(self):
        return self.len * self.width


    def display(self):
        print(f"The length of rectangle is: {self.len}")
        print(f"The width of rectangle is: {self.width}")
        print(f"The perimeter of rectangle is: {self.perimeter()}")
        print(f"The area of rectangle is: {self.Area()}")


len = float(input("Enter length: "))
width = float(input("Enter width: "))
obj = Rectangle(len, width)
obj.display()

print("***************************************************************")

class BankAccount:
    def __init__(self, acc_num, name, bal):
        self.acc_num = acc_num
        self.name = name
        self.bal = bal

    def deposit(self):
        acc_num = int(input("enter the account number: "))
        if acc_num == self.acc_num:
            balance = float(input("enter the deposit money : "))
            self.bal = self.bal + balance
            print("Deposit successfully", self.bal)
        else:
            print("wrong id")

        

    def withdrawl(self):
        acc_num = int(input("enter the account number: "))
        if acc_num == self.acc_num:
            balance = float(input("enter the withdrawel money : "))
            if balance < self.bal:
                self.bal = self.bal - balance
                print("withdrawel successfully", self.bal)
            else:
                print("insufficient balance, please enter less than")


        else:
            print("wrong id")

    
            
    def display(self):
        self.deposit()
        self.withdrawl()

obj = BankAccount(1234,"hussain",0)
obj.display()
print("***************************************************************")



