
import json
import random
import string
from pathlib import Path


class Bank:

    database = Path(__file__).parent / "data.json"
    data = []

    # Load existing account details
    try:
        if database.exists():
            with open(database, "r") as fs:
                data = json.load(fs)
        else:
            with open(database, "w") as fs:
                json.dump([], fs)

    except (json.JSONDecodeError, OSError) as err:
        print("Error loading data:", err)

    # Save account details
    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    # Generate account number
    @classmethod
    def __accountgenerate(cls):

        while True:
            alpha = random.choices(string.ascii_letters, k=3)
            num = random.choices(string.digits, k=3)
            spchar = random.choices("!@#$%^&*", k=1)

            account = alpha + num + spchar
            random.shuffle(account)

            accountNo = "".join(account)

            if not any(i["accountNo"] == accountNo for i in cls.data):
                return accountNo

    # Find account
    @classmethod
    def __finduser(cls, accnumber, pin):

        userdata = [
            i for i in cls.data
            if i["accountNo"] == accnumber and i["pin"] == pin
        ]

        return userdata

    # Create account
    def Createaccount(self):

        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "email": input("Enter your email: "),
            "pin": input("Create a 4 digit PIN: "),
            "accountNo": Bank.__accountgenerate(),
            "balance": 0
        }

        if info["age"] < 18:
            print("Sorry, age must be 18 or above.")

        elif len(info["pin"]) != 4 or not info["pin"].isdigit():
            print("PIN must contain exactly 4 digits.")

        else:
            print("\nAccount created successfully!")

            for i in info:
                if i != "pin":
                    print(f"{i}: {info[i]}")

            print("Please save your account number.")

            Bank.data.append(info)
            Bank.__update()

    # Deposit money
    def depositmoney(self):

        accnumber = input("Enter your account number: ")
        pin = input("Enter your PIN: ")

        userdata = Bank.__finduser(accnumber, pin)

        if not userdata:
            print("Account not found.")
            return

        amount = int(input("Enter deposit amount: "))

        if amount <= 0:
            print("Enter a valid amount.")

        elif amount > 10000:
            print("Maximum deposit limit is 10000.")

        else:
            userdata[0]["balance"] += amount
            Bank.__update()

            print("Money deposited successfully!")
            print("Available balance:", userdata[0]["balance"])

    # Withdraw money
    def withdrawmoney(self):

        accnumber = input("Enter your account number: ")
        pin = input("Enter your PIN: ")

        userdata = Bank.__finduser(accnumber, pin)

        if not userdata:
            print("Account not found.")
            return

        amount = int(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Enter a valid amount.")

        elif amount > userdata[0]["balance"]:
            print("Insufficient balance.")

        else:
            userdata[0]["balance"] -= amount
            Bank.__update()

            print("Money withdrawn successfully!")
            print("Available balance:", userdata[0]["balance"])

    # Show account details
    def showdetails(self):

        accnumber = input("Enter your account number: ")
        pin = input("Enter your PIN: ")

        userdata = Bank.__finduser(accnumber, pin)

        if not userdata:
            print("Account not found.")
            return

        print("\n===== ACCOUNT DETAILS =====")

        for i in userdata[0]:
            if i != "pin":
                print(f"{i}: {userdata[0][i]}")

    # Update account details
    def updatedetails(self):

        accnumber = input("Enter your account number: ")
        pin = input("Enter your PIN: ")

        userdata = Bank.__finduser(accnumber, pin)

        if not userdata:
            print("Account not found.")
            return

        print("\n1. Update name")
        print("2. Update email")
        print("3. Update PIN")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            userdata[0]["name"] = input("Enter new name: ")

        elif choice == 2:
            userdata[0]["email"] = input("Enter new email: ")

        elif choice == 3:
            newpin = input("Enter new 4 digit PIN: ")

            if len(newpin) != 4 or not newpin.isdigit():
                print("Invalid PIN.")
                return

            userdata[0]["pin"] = newpin

        else:
            print("Invalid choice.")
            return

        Bank.__update()
        print("Account details updated successfully!")

    # Delete account
    def Delete(self):

        accnumber = input("Enter your account number: ")
        pin = input("Enter your PIN: ")

        userdata = Bank.__finduser(accnumber, pin)

        if not userdata:
            print("Account not found.")
            return

        check = input("Are you sure you want to delete your account? (y/n): ")

        if check.lower() == "y":
            Bank.data.remove(userdata[0])
            Bank.__update()
            print("Account deleted successfully!")

        else:
            print("Account deletion cancelled.")


# Main menu
user = Bank()

while True:

    print("\n========== BANK MANAGEMENT SYSTEM ==========")
    print("1. Create an account")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. View account details")
    print("5. Update account details")
    print("6. Delete account")
    print("7. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            user.Createaccount()

        elif choice == 2:
            user.depositmoney()

        elif choice == 3:
            user.withdrawmoney()

        elif choice == 4:
            user.showdetails()

        elif choice == 5:
            user.updatedetails()

        elif choice == 6:
            user.Delete()

        elif choice == 7:
            print("Thank you for using our banking system!")
            break

        else:
            print("Please select a valid option.")

    except ValueError:
        print("Please enter a valid input.")

    except Exception as err:
        print("Something went wrong:", err)
