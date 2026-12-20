# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 3
# Question Number: Q3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder_name, initial_balance=0.0):
        self._account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self.history = [f"Account opened with balance: Rs.{self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def is_valid_account_number(acc_no):
        return acc_no.isdigit() and len(acc_no) >= 6

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited: Rs.{amount:.2f} | Balance: Rs.{self.__balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Insufficient balance (overdraft protection).")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew: Rs.{amount:.2f} | Balance: Rs.{self.__balance:.2f}")
        return True

    def transfer(self, target_account, amount):
        if self.withdraw(amount):
            target_account.deposit(amount)
            self.history.append(f"Transferred Rs.{amount:.2f} to {target_account._account_number}")
            target_account.history.append(f"Received Rs.{amount:.2f} from {self._account_number}")
            return True
        return False

def main():
    accounts = {}
    while True:
        print("\n--- Multi-Account Banking Application ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. View Account Details & History")
        print("6. Update Bank Interest Rate")
        print("7. Exit")

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            acc_no = input("Enter account number (at least 6 digits): ").strip()
            if not BankAccount.is_valid_account_number(acc_no):
                print("Invalid account number.")
                continue
            if acc_no in accounts:
                print("Account already exists.")
                continue
            name = input("Enter holder name: ").strip()
            bal = float(input("Enter initial balance: "))
            accounts[acc_no] = BankAccount(acc_no, name, bal)
            print(f"Account created. Total accounts: {BankAccount.total_accounts}")
        elif choice == "2":
            acc_no = input("Enter account number: ").strip()
            if acc_no in accounts:
                amt = float(input("Enter amount to deposit: "))
                accounts[acc_no].deposit(amt)
            else:
                print("Account not found.")
        elif choice == "3":
            acc_no = input("Enter account number: ").strip()
            if acc_no in accounts:
                amt = float(input("Enter amount to withdraw: "))
                accounts[acc_no].withdraw(amt)
            else:
                print("Account not found.")
        elif choice == "4":
            src = input("Enter source account number: ").strip()
            dst = input("Enter destination account number: ").strip()
            if src in accounts and dst in accounts:
                amt = float(input("Enter amount to transfer: "))
                accounts[src].transfer(accounts[dst], amt)
            else:
                print("One or both accounts not found.")
        elif choice == "5":
            acc_no = input("Enter account number: ").strip()
            if acc_no in accounts:
                acc = accounts[acc_no]
                print(f"Account: {acc._account_number} | Holder: {acc.holder_name} | Balance: Rs.{acc.get_balance():.2f} | Interest Rate: {BankAccount.interest_rate * 100:.2f}%")
                for entry in acc.history:
                    print(" -", entry)
            else:
                print("Account not found.")
        elif choice == "6":
            rate = float(input("Enter new interest rate (e.g., 0.05 for 5%): "))
            BankAccount.update_interest_rate(rate)
            print(f"Updated interest rate to {BankAccount.interest_rate * 100:.2f}%")
        elif choice == "7":
            print("Exiting banking application.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
