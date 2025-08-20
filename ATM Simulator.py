import os
import time


class UserData:
    def __init__(self, name, PIN: str, balance=0) -> None:
        self.name = name
        self.__pin = PIN
        self.__balance = balance
        self.user_id = os.urandom(16)

    def check_PIN(self, entered_pin: str) -> bool:
        return entered_pin == self.__pin

    def deposit(self, amount: int):
        self.__balance += amount

    def withdraw(self, amount: int):
        if amount > self.__balance:
            return False
        self.__balance -= amount

    def check_balance(self):
        return self.__balance


class ATM_Interface:
    @staticmethod
    def main_menu():
        while True:
            print(
                """===MAIN MENU===

1. Deposit
2. Withdraw
3. Check Balance
4. Exit
"""
            )
            choice = input("Please enter your choice 1-4 from above: ")

            match choice:
                case "1":
                    session.process_deposit()
                    continue
                case "2":
                    session.process_withdraw()
                    continue
                case "3":
                    session.check_balance()
                    continue
                case "4":
                    session.exit_atm()
                case _:
                    print("Invalid input!")
                    continue

    @staticmethod
    def get_PIN():
        return input("Please enter your 4 digits PIN: ")

    @staticmethod
    def get_deposit_amount():
        print("===DEPOSIT===")
        while True:
            amount = input(
                "Please enter the amount you wish to deposit (Enter 0 to cancel): "
            )
            try:
                amount_int = int(amount)
            except ValueError:
                print("Invalid input. Please enter number!")
                continue
            if amount_int < 0:
                print("The deposit amount must be greater than 0!")
                continue
            if amount_int == 0:
                return
            return amount_int

    @staticmethod
    def get_withdrawal_amount():
        print("===WITHDRAW===")
        while True:
            amount = input(
                "Please enter the amount you wish to withdraw (Enter 0 to cancel): "
            )
            try:
                amount_int = int(amount)
            except ValueError:
                print("Invalid input. Please enter number!")
                continue
            if amount_int < 0:
                print("The withdraw amount must be greater than 0!")
                continue
            if amount_int == 0:
                return False
            return amount_int

    @staticmethod
    def sleep(seconds):
        time.sleep(seconds)

    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")


class ATM_Session:
    def __init__(self, account) -> None:
        self.acc = account
        self.MAX_ATTEMPT = 3
        self.interface = ATM_Interface

    def authenticate(self):
        print("===Welcome===")
        attempted = 0
        while attempted < 3:
            if self.acc.check_PIN(self.interface.get_PIN()):
                self.interface.main_menu()
                return
            else:
                attempted += 1
                print(f"Wrong! Attempt left: {self.MAX_ATTEMPT - attempted}")
                continue
        else:
            print("Your account has been blocked. Please contact customer service.")
            exit()

    def process_deposit(self):
        amount = self.interface.get_deposit_amount()
        if not amount:
            return
        self.acc.deposit(amount)
        print(self.acc.check_balance())

    def process_withdraw(self):
        amount = self.interface.get_withdrawal_amount()
        if not amount:
            return
        if not self.acc.withdraw(amount):
            print("Sorry, but your balance isn't sufficient to withdraw.")
            return
        print(self.acc.check_balance())

    def check_balance(self):
        print(f"Your balance is: Rp. {self.acc.check_balance():,}".replace(",", "."))

    @staticmethod
    def exit_atm():
        exit()


user1 = UserData("Joni", "1234")
session = ATM_Session(user1)
session.authenticate()
