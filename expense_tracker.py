
# ==========================================
# PERSONAL EXPENSE TRACKER
# ==========================================

# Display application heading
print("=" * 45)
print("          PERSONAL EXPENSE TRACKER")
print("=" * 45)


# Store all financial transactions
transactions = []


# ==========================================
# 1. FUNCTION TO ADD INCOME
# ==========================================

def add_income():

    description = input("Enter income description: ").strip()

    try:
        amount = float(input("Enter income amount: ₦"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        transaction = {
            "type": "income",
            "description": description,
            "amount": amount
        }

        transactions.append(transaction)

        print("Income added successfully!")

    except ValueError:
        print("Invalid amount. Please enter a number.")


# ==========================================
# 2. FUNCTION TO ADD EXPENSE
# ==========================================

def add_expense():

    description = input("Enter expense description: ").strip()

    category = input("Enter expense category: ").strip()

    try:
        amount = float(input("Enter expense amount: ₦"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        transaction = {
            "type": "expense",
            "description": description,
            "category": category,
            "amount": amount
        }

        transactions.append(transaction)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount. Please enter a number.")


# ==========================================
# 3. FUNCTION TO VIEW TRANSACTIONS
# ==========================================

def view_transactions():

    if not transactions:
        print("No transactions recorded yet.")
        return

    print("\n========== TRANSACTION HISTORY ==========")

    for index, transaction in enumerate(transactions, start=1):

        print(f"\nTransaction {index}")
        print(f"Type: {transaction['type']}")
        print(f"Description: {transaction['description']}")
        print(f"Amount: ₦{transaction['amount']:,.2f}")

        if transaction["type"] == "expense":
            print(f"Category: {transaction['category']}")


# ==========================================
# 4. FUNCTION TO CALCULATE FINANCIAL SUMMARY
# ==========================================

def financial_summary():

    total_income = 0
    total_expenses = 0

    for transaction in transactions:

        if transaction["type"] == "income":
            total_income += transaction["amount"]

        elif transaction["type"] == "expense":
            total_expenses += transaction["amount"]

    balance = total_income - total_expenses

    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total Income: ₦{total_income:,.2f}")
    print(f"Total Expenses: ₦{total_expenses:,.2f}")
    print(f"Available Balance: ₦{balance:,.2f}")


# ==========================================
# 5. MAIN APPLICATION MENU
# ==========================================

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Financial Summary")
    print("5. Exit")

    choice = input("Select an option (1-5): ").strip()

    if choice == "1":
        add_income()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        view_transactions()

    elif choice == "4":
        financial_summary()

    elif choice == "5":
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid option. Please select 1-5.")
