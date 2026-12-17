
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, account_number, balance):
        self.name = name
        self._account_number = account_number
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return number.isdigit() and len(number) == 10

    @classmethod
    def update_interest(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")
        else:
            print("Invalid interest rate.")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful.")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.__balance:
            print("Insufficient balance!")
        elif self == other:
            print("Cannot transfer to same account.")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful.")

    def display(self):
        print("\nName:", self.name)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")
        print("Transaction History:", self.history)


accounts = {}

while True:
    print("\n--- BANKING MENU ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display Account")
    print("6. Update Interest Rate")
    print("7. Total Accounts")
    print("8. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            name = input("Enter name: ")
            number = input("Enter 10-digit account number: ")

            if not BankAccount.validate_account(number):
                print("Invalid account number.")
                continue
            if number in accounts:
                print("Account already exists.")
                continue

            balance = float(input("Enter initial balance: "))
            if balance < 0:
                print("Invalid balance.")
                continue

            accounts[number] = BankAccount(name, number, balance)
            print("Account created successfully.")

        elif choice == 2:
            number = input("Enter account number: ")
            if number in accounts:
                amount = float(input("Enter deposit amount: "))
                accounts[number].deposit(amount)
            else:
                print("Account not found.")

        elif choice == 3:
            number = input("Enter account number: ")
            if number in accounts:
                amount = float(input("Enter withdrawal amount: "))
                accounts[number].withdraw(amount)
            else:
                print("Account not found.")

        elif choice == 4:
            sender = input("Enter sender account number: ")
            receiver = input("Enter receiver account number: ")

            if sender in accounts and receiver in accounts:
                amount = float(input("Enter transfer amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
            else:
                print("Account not found.")

        elif choice == 5:
            number = input("Enter account number: ")
            if number in accounts:
                accounts[number].display()
            else:
                print("Account not found.")

        elif choice == 6:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest(rate)

        elif choice == 7:
            print("Total Accounts:", BankAccount.total_accounts)

        elif choice == 8:
            print("Thank you for banking!")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid numeric input.")
