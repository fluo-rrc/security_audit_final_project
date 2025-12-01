"""
Description: This is a script to simulate an ATM machine.
Author: Fan Luo
Date: 6-10-2024
"""
from random import randint
import os
from time import sleep

menu_options = {
    "D": "Deposit",
    "W": "Withdraw",
    "Q": "Quit"
}

account_balance = float(randint(-1000, 10000))

user_selection: str = ""

while user_selection != "Q":
    print("*" * 40)
    print("PIXELL RIVER FINANCIAL".center(40))
    print("ATM Simulator".center(40))
    print(f"Your current balance is: {account_balance:,.2f}".center(40))
    for key, value in menu_options.items():
        print(f"{value}: {key}".center(40))
    print("*" * 40)

    user_selection: str = ""

    while user_selection not in menu_options:
        user_selection = input("Enter your selection: ").upper().strip()
        if user_selection not in menu_options:
            print("*" * 40)
            print("INVALID SELECTION".center(40))
            print("*" * 40)

    if user_selection == "D":
        transaction_amount: float = \
            float(input("Enter amount of transaction: "))
        account_balance += transaction_amount
    elif user_selection == "W":
        transaction_amount: float = \
            float(input("Enter amount of transaction: "))
        if transaction_amount > account_balance:
            print("*" * 40)
            print("INSUFFICIENT FUNDS".center(40))
            print("*" * 40)
        else:
            account_balance -= transaction_amount

    print("*" * 40)
    print(f"Your current balance is: ${account_balance:,.2f}")
    print("*" * 40)

    sleep(3)

    os.system('cls' if os.name == 'nt' else 'clear')

# pr test