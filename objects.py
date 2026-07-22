class BankAccount:
     def __init__(self, account_number, balance, owner_name, date_opened):
        self.account_number = account_number
        self.balance = balance
        self.owner_name = owner_name
        self.date_opened = date_opened    

     def deposit(self, amount):
        self.balance += amount
        print(f"Deposited Ksh {amount}")

     def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew Ksh {amount}")
        else:
            print("Insufficient balance!")

     def display_info(self):
        print("----- Bank Account -----")
        print(f"Owner: {self.owner_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: Ksh {self.balance}")
        print(f"Date Opened: {self.date_opened}")

account1 = BankAccount("123456", 5000, "Emmanuel", "14/07/2026")

account2 = BankAccount("789101", 10000, "James", "01/01/2026")

account1.deposit(2000)
account1.withdraw(1000)
account1.display_info()

account2.deposit(500)
account2.withdraw(3000)
account2.display_info()
