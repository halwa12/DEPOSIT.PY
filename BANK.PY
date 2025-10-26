class BankAccount:
    def __init__(self, account_number, customer_name, date_of_opening, balance=0.0):
        self.account_number = account_number
        self.customer_name = customer_name
        self.date_of_opening = date_of_opening
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
            return amount
        else:
            print("Deposit amount must be positive.")
            return 0

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.")
            return "Insufficient balance"
        else:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
            return amount

    def check_balance(self):
        print(f"Current Balance: {self.balance}")
        return self.balance

    def customer_details(self):
        print(f"Customer Name: {self.customer_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Date of Opening: {self.date_of_opening}")
        print(f"Balance: {self.balance}")
