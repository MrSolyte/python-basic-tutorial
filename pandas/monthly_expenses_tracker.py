import pandas as pd

#Create monthly expense records
data = {
    "Category": [
        "Food", "Transport", "Rent",
        "Food", "Internet", "Transport", "Electricity"
    ],
    "Amount": [15000, 5000, 100000, 20000, 10000, 7000, 12000]
}

#Create DataFrame
df = pd.DataFrame(data)

    #Calculate total expenses
total_expenses = df["Amount"].sum()

#                Group expenses by category and calculate total per category
category_expenses = df.groupby("Category")["Amount"].sum()

#           Identify the category with the highest spending
highest_category = category_expenses.idxmax()

            #Filter expenses above 10,000
large_expenses = df[df["Amount"] > 10000]

#Display results
print("Expense Records:")
print(df)

print("\nTotal Expenses:", total_expenses)

print("\nExpenses by Category:")
print(category_expenses)

print("\nHighest Spending Category:", highest_category)

print("\nExpenses Above 10,000:")
print(large_expenses)