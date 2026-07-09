# -------------------------------
# BASIC CALCULATOR
#  Python Mini Project
# -------------------------------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


print("=" * 40)
print("      BASIC CALCULATOR")
print("=" * 40)

while True:
    print("\nChoose an Operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "5":
        print("\nThank you for using the Calculator!")
        break

    if choice in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Enter First Number: "))
            num2 = float(input("Enter Second Number: "))

            if choice == "1":
                result = add(num1, num2)
                print(f"\nResult: {num1} + {num2} = {result}")

            elif choice == "2":
                result = subtract(num1, num2)
                print(f"\nResult: {num1} - {num2} = {result}")

            elif choice == "3":
                result = multiply(num1, num2)
                print(f"\nResult: {num1} × {num2} = {result}")

            elif choice == "4":
                result = divide(num1, num2)
                print(f"\nResult: {num1} ÷ {num2} = {result}")

        except ValueError:
            print("\nInvalid Input! Please enter numeric values only.")

    else:
        print("\nInvalid Choice! Please select between 1 and 5.")








# -----------------------------------------
# STUDENT RESULT MANAGEMENT SYSTEM
# College Level Python Mini Project
# -----------------------------------------

students = {}

# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "Fail"

# Add Student
def add_student():
    name = input("Enter Student Name: ")

    marks = []

    print("Enter marks for 5 subjects:")

    for i in range(5):
        mark = float(input(f"Subject {i+1}: "))
        marks.append(mark)

    average = sum(marks) / len(marks)
    grade = calculate_grade(average)

    students[name] = {
        "Marks": marks,
        "Average": average,
        "Grade": grade
    }

    print("\nStudent Added Successfully!")

# Display All Students
def display_students():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    print("\n========== STUDENT RECORDS ==========")

    for name, data in students.items():
        print("\nStudent Name :", name)
        print("Marks        :", data["Marks"])
        print("Average      :", round(data["Average"], 2))
        print("Grade        :", data["Grade"])

# Find Topper
def find_topper():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    topper = max(students, key=lambda x: students[x]["Average"])

    print("\n========== TOPPER ==========")
    print("Name    :", topper)
    print("Average :", round(students[topper]["Average"],2))
    print("Grade   :", students[topper]["Grade"])

# Search Student
def search_student():

    name = input("Enter Student Name: ")

    if name in students:
        print("\nStudent Found!")
        print("Marks   :", students[name]["Marks"])
        print("Average :", round(students[name]["Average"],2))
        print("Grade   :", students[name]["Grade"])
    else:
        print("Student Not Found!")

# Main Program
while True:

    print("\n===================================")
    print(" STUDENT RESULT MANAGEMENT SYSTEM")
    print("===================================")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Find Topper")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter Choice (1-5): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        find_topper()

    elif choice == "4":
        search_student()

    elif choice == "5":
        print("\nThank You!")
        break

    else:
        print("Invalid Choice! Try Again.")




# -----------------------------------------
# EXPENSE TRACKER
# College Level Python Mini Project
# -----------------------------------------

FILE_NAME = "expenses.txt"

# Function to add an expense
def add_expense():
    try:
        category = input("Enter Expense Category: ")
        amount = float(input("Enter Amount: "))

        file = open(FILE_NAME, "a")
        file.write(f"{category},{amount}\n")
        file.close()

        print("\nExpense Added Successfully!")

    except ValueError:
        print("Invalid Amount! Please enter numbers only.")

# Function to view all expenses
def view_expenses():
    try:
        file = open(FILE_NAME, "r")
        data = file.readlines()

        if len(data) == 0:
            print("\nNo Expenses Found!")
        else:
            print("\n========== EXPENSE LIST ==========")
            total = 0

            for line in data:
                category, amount = line.strip().split(",")
                print(f"Category: {category}   Amount: ₹{amount}")
                total += float(amount)

            print("----------------------------------")
            print(f"Total Expense = ₹{total}")

        file.close()

    except FileNotFoundError:
        print("\nNo Expense File Found!")

# Function to search by category
def search_expense():
    try:
        category_name = input("Enter Category to Search: ")

        file = open(FILE_NAME, "r")
        found = False

        print("\nMatching Expenses:")

        for line in file:
            category, amount = line.strip().split(",")

            if category.lower() == category_name.lower():
                print(f"{category} : ₹{amount}")
                found = True

        if not found:
            print("No Record Found!")

        file.close()

    except FileNotFoundError:
        print("Expense File Not Found!")

# Main Menu
while True:

    print("\n=================================")
    print("       EXPENSE TRACKER")
    print("=================================")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Exit")

    choice = input("Enter Your Choice (1-4): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_expense()

    elif choice == "4":
        print("\nThank You!")
        break

    else:
        print("Invalid Choice! Try Again.")




# ---------------------------------------------
# BANK ACCOUNT SYSTEM (OOP)
# College Level Python Mini Project
# ---------------------------------------------

import re

# Base Class
class Account:

    def __init__(self, account_no, holder_name, balance):

        # Validate account number (8 digits)
        if re.fullmatch(r"\d{8}", account_no):
            self.account_no = account_no
        else:
            raise ValueError("Account Number must contain exactly 8 digits.")

        self.holder_name = holder_name
        self.__balance = balance      # Encapsulation

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"₹{amount} Deposited Successfully.")
        else:
            print("Invalid Deposit Amount.")

    def withdraw(self, amount):

        if amount <= self.__balance:
            self.__balance -= amount
            print(f"₹{amount} Withdrawn Successfully.")
        else:
            print("Insufficient Balance.")

    def get_balance(self):
        return self.__balance

    def display(self):
        print("\n------- Account Details -------")
        print("Account Number :", self.account_no)
        print("Account Holder :", self.holder_name)
        print("Balance        : ₹", self.__balance)


# Child Class
class SavingsAccount(Account):

    def withdraw(self, amount):
        print("\nSavings Account")
        super().withdraw(amount)


# Child Class
class CurrentAccount(Account):

    def withdraw(self, amount):
        print("\nCurrent Account")
        super().withdraw(amount)


# ---------------- Main Program ----------------

try:

    acc_no = input("Enter 8-Digit Account Number: ")
    name = input("Enter Account Holder Name: ")
    balance = float(input("Enter Initial Balance: "))

    print("\nSelect Account Type")
    print("1. Savings Account")
    print("2. Current Account")

    choice = input("Enter Choice: ")

    if choice == "1":
        account = SavingsAccount(acc_no, name, balance)

    elif choice == "2":
        account = CurrentAccount(acc_no, name, balance)

    else:
        print("Invalid Choice!")
        exit()

    while True:

        print("\n========== BANK MENU ==========")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Display Account Details")
        print("5. Exit")

        option = input("Enter Choice: ")

        if option == "1":
            amount = float(input("Enter Deposit Amount: "))
            account.deposit(amount)

        elif option == "2":
            amount = float(input("Enter Withdrawal Amount: "))
            account.withdraw(amount)

        elif option == "3":
            print("Current Balance: ₹", account.get_balance())

        elif option == "4":
            account.display()

        elif option == "5":
            print("\nThank You for Using the Bank System!")
            break

        else:
            print("Invalid Choice!")

except ValueError as e:
    print("Error:", e)



import numpy as np

print("=================================")
print("   NUMPY STATISTICS DASHBOARD")
print("=================================")

# Take input from user
numbers = input("Enter numbers separated by spaces: ")

try:
    # Convert input into NumPy array
    data = np.array(list(map(float, numbers.split())))

    print("\n========== RESULT ==========")
    print("Numbers            :", data)
    print("Total Numbers      :", len(data))
    print("Sum                :", np.sum(data))
    print("Mean               :", np.mean(data))
    print("Median             :", np.median(data))
    print("Maximum            :", np.max(data))
    print("Minimum            :", np.min(data))
    print("Standard Deviation :", round(np.std(data), 2))
    print("============================")

except ValueError:
    print("Invalid Input! Please enter only numbers.")