class person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender


    def talks(self,words):
        print(f"{self.name} talks and says {words}")


person1 = person("James",29,"Male")
print(type(person1))
print(person1.name)
print(person1.age)
print(person1.gender)
person1.talks("Hello, this is OOP ")


person2 = person("Jane",25,"Female")
print(type(person2))
print(person2.name)
print(person2.age)
print(person2.gender)
person2.talks("Hi, this is Python")

#task OOP Task 1.Create a class called BankAccount 
# with the following attributes: 
#-account number -balance -owner name -date opened 
#2.Give the above BankAccount class the following behaviour or methods: 
#-deposit() -withdraw() -display_info() 
#3.Create two BankAccount objects that can deposit, 
#withdraw and display_info
from datetime import datetime
today=datetime.today()

class BankAccount:
    def __init__(self,account_number,balance,owner_name,date_opened=today):
        self.accountnumber=account_number
        self.balance=balance
        self.owner_name=owner_name
        self.dateopened=date_opened
    def deposit(self,amount:float):
        if amount>0:
            self.balance += amount
            print(f"deposited{amount}sucessfully.")
        else:
            print("deposit must be positive")

    def withdraw(self,amount:float):
        if amount<0:
            print("withraw must be positive")
        elif amount>self.balance:
            print(f"insufficient balance current balance{self.balance}")
        else:
            self.balance-= amount
            print(f"amount withdrawn successfully")


    def display_info(self):
        print(f"Owner Name:     {self.owner_name}")
        print(f"Account Number: {self.accountnumber}")
        print(f"Date Opened:    {self.dateopened}")
        print(f"Current Balance:{self.balance:.2f}")
           
if __name__ == "__main__":
    
    print("Creating Account 1...")

account1 = BankAccount(account_number="987654321", 
                       owner_name="Alice Smith", 
                       balance=500.0)
account1.display_info()
account1.deposit(150.0)
account1.withdraw(50.0)
account1.display_info()
print(account1.display_info)
 

