class Bank:
    bank_name = "State Bank Of India"
    total_customers = 0
    interest_rate = 0.04 

    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
        self.account_number = Bank.total_customers + 1001
        Bank.total_customers += 1

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient funds!")

    def show_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")
        print(f"Available Balance: ₹{self.balance:.2f}")

    def transfer(self, receiver, amount):
        if self.balance >= amount:
            self.withdraw(amount)
            receiver.deposit(amount)
            print(f"₹{amount} transferred to {receiver.account_holder}")
        else:
            print("Transfer failed due to insufficient balance.")

    def apply_interest(self):
        interest = self.balance * Bank.interest_rate
        self.balance += interest
        print(f"Interest of ₹{interest:.2f} applied to {self.account_holder}'s account.")

    @classmethod
    def show_total_customers(cls):
        print(f"Total Customers: {cls.total_customers}")

    @staticmethod
    def bank_info():
        print("Welcome to State Bank Of India")

    def __str__(self):
        return f"[{self.account_number}] {self.account_holder} - Balance: ₹{self.balance:.2f}"

    def __gt__(self, other):
        return self.balance > other.balance

    def clone_account(self):
        return Bank(self.account_holder + "_Clone", self.balance)

class SavingsAccount(Bank):
    min_balance = 500
    interest_rate = 0.05 

    def withdraw(self, amount):
        if self.balance - amount >= SavingsAccount.min_balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully from Savings Account.")
        else:
            print(f"Cannot withdraw ₹{amount}. Minimum balance of ₹{SavingsAccount.min_balance} must be maintained.")

    def apply_interest(self):
        interest = self.balance * SavingsAccount.interest_rate
        self.balance += interest
        print(f"Interest of ₹{interest:.2f} applied to Savings Account of {self.account_holder}.")

    def __str__(self):
        return f"[{self.account_number}] {self.account_holder} (Savings) - Balance: ₹{self.balance:.2f}"


def main():
    Bank.bank_info()
    accounts = {}

    for i in range(3):
        name = input(f"\nEnter name for Customer {i+1}: ")
        balance = float(input(f"Enter opening balance for {name}: ₹"))
        acc_type = input("Account type (normal/savings): ").strip().lower()

        if acc_type == 'savings':
            accounts[name] = SavingsAccount(name, balance)
        else:
            accounts[name] = Bank(name, balance)

    while True:
        print("\n--- Banking Menu ---")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Apply Interest")
        print("6. Clone Account")
        print("7. Compare Accounts")
        print("8. Show Total Customers")
        print("9. Exit")

        choice = input("Enter your choice (1-9): ")

        if choice == '1':
            name = input("Enter customer name: ")
            if name in accounts:
                accounts[name].show_balance()
            else:
                print("Customer not found.")

        elif choice == '2':
            name = input("Enter customer name: ")
            if name in accounts:
                amount = float(input("Enter deposit amount: ₹"))
                accounts[name].deposit(amount)
            else:
                print("Customer not found.")

        elif choice == '3':
            name = input("Enter customer name: ")
            if name in accounts:
                amount = float(input("Enter withdrawal amount: ₹"))
                accounts[name].withdraw(amount)
            else:
                print("Customer not found.")

        elif choice == '4':
            sender = input("Enter sender name: ")
            receiver = input("Enter receiver name: ")
            if sender in accounts and receiver in accounts:
                amount = float(input("Enter transfer amount: ₹"))
                accounts[sender].transfer(accounts[receiver], amount)
            else:
                print("One or both customers not found.")

        elif choice == '5':
            name = input("Enter customer name: ")
            if name in accounts:
                accounts[name].apply_interest()
            else:
                print("Customer not found.")

        elif choice == '6':
            name = input("Enter customer name to clone: ")
            if name in accounts:
                acc = accounts[name]
                if isinstance(acc, SavingsAccount):
                    clone = SavingsAccount(acc.account_holder + "_Clone", acc.balance)
                else:
                    clone = acc.clone_account()
                accounts[clone.account_holder] = clone
                print("Clone Account Created:")
                print(clone)
            else:
                print("Customer not found.")

        elif choice == '7':
            name1 = input("Enter first customer name: ")
            name2 = input("Enter second customer name: ")
            if name1 in accounts and name2 in accounts:
                if accounts[name1] > accounts[name2]:
                    print(f"{name1} has more balance.")
                else:
                    print(f"{name2} has more balance.")
            else:
                print("One or both customers not found.")

        elif choice == '8':
            Bank.show_total_customers()

        elif choice == '9':
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
