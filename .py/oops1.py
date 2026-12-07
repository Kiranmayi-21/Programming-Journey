from abc import ABC, abstractmethod
# 1. Abstraction - Abstract Base Class
class Account(ABC):
    def _init_(self, account_number, holder_name, balance=0):
        self.__account_number = account_number   # Encapsulation (private attribute)
        self.holder_name = holder_name
        self.__balance = balance
    # Abstract method (must be implemented in child classes)
    @abstractmethod
    def account_type(self):
        pass
    # Deposit method (common to all accounts)
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}. New Balance: {self.__balance}")
        else:
            print("Deposit amount must be positive!")
    # Withdraw method
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}. New Balance: {self.__balance}")
        else:
            print("Insufficient balance!")
    # Getter method for balance (Encapsulation - controlled access)
    def get_balance(self):
        return self.__balance
# 2. Inheritance
class SavingsAccount(Account):
    def account_type(self):
        return "Savings Account"
class CurrentAccount(Account):
    def account_type(self):
        return "Current Account"
# 3. Polymorphism (same method behaves differently for each account type)
def show_account_details(account: Account):
    print(f"Account Type: {account.account_type()}, Holder: {account.holder_name}, Balance: {account.get_balance()}")
# 4. Using the classes
if _name_ == "_main_":
    # Creating objects (Instances)
    acc1 = SavingsAccount(1001, "SriMa", 500000)
    acc2 = CurrentAccount(1002, "MadhuSri", 100000)

    # Operations
    acc1.deposit(200000)
    acc1.withdraw(150000)
    acc2.withdraw(500000) # Should show insufficient balance

    # Polymorphism in action
    for account in [acc1, acc2]:
        show_account_details(account)
