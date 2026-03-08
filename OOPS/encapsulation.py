class BankAccount():
    def __init__(self,balance):
       self.balance = balance
      
    def deposit(self,amount):
       self.balance += amount
       print(f"Deposited {amount}. New balance: {self.balance}")
       
    def withdraw(self,amount):
        
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient balance")
            
account = BankAccount(1000)

account.deposit(500)
account.withdraw(200)
account.withdraw(1500)
       