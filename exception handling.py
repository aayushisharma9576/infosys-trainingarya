#banking application with exception handling

class CreateAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        print("Account created successfully!")


class DepositMoney:
    def deposit(self, account, amount):
        try:
            if amount <= 0:
                raise ValueError("Amount must be positive")

            account.balance += amount
            print("Money deposited successfully!")

        except ValueError as e:
            print("Error:", e)


class WithdrawMoney:
    def withdraw(self, account, amount):
        try:
            if amount <= 0:
                raise ValueError("Enter valid amount")

            if amount > account.balance:
                raise Exception("Insufficient balance")

            account.balance -= amount
            print("Money withdrawn successfully!")

        except (ValueError, Exception) as e:
            print("Error:", e)


class CheckBalance:
    def check(self, account):
        print("Account Holder:", account.name)
        print("Available Balance:", account.balance)


# Main Program
name = input("Enter your name: ")
account = CreateAccount(name, 5000)

deposit = DepositMoney()
withdraw = WithdrawMoney()
check = CheckBalance()

while True:
    print("\n1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter account holder name: ")
            account = CreateAccount(name, 0)

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))
            deposit.deposit(account, amount)

        elif choice == 3:
            amount = float(input("Enter withdrawal amount: "))
            withdraw.withdraw(account, amount)

        elif choice == 4:
            check.check(account)

        elif choice == 5:
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
        

