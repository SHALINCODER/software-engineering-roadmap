
monthly_income = float(input("Enter your monthly income: "))



rent_expense = float(input("Enter your rent expense: "))
food_expense = float(input("Enter your food expense: "))
transport_expense = float(input("Enter your transport expense: "))
bills_expense = float(input("Enter your bills expense: "))
other_expenses = float(input("Enter your other expenses: "))

total_expenses = (
    rent_expense
    + food_expense
    + transport_expense
    + bills_expense
    + other_expenses
)

remaining_balance = monthly_income - total_expenses

savings_percentage = (remaining_balance / monthly_income) * 100


print("""
========================================
       MONTHLY FINANCE SUMMARY
========================================
""")



print(f"Monthly Income:       Rs. {monthly_income:,.2f}")

print("\nEXPENSE BREAKDOWN")
print("----------------------------------------")

print(f"Rent:                 Rs. {rent_expense:,.2f}")
print(f"Food:                 Rs. {food_expense:,.2f}")
print(f"Transport:            Rs. {transport_expense:,.2f}")
print(f"Bills:                Rs. {bills_expense:,.2f}")
print(f"Other Expenses:       Rs. {other_expenses:,.2f}")

print("----------------------------------------")

print(f"Total Expenses:       Rs. {total_expenses:,.2f}")
print(f"Remaining Balance:    Rs. {remaining_balance:,.2f}")
print(f"Savings Percentage:   {savings_percentage:.2f}%")

print("========================================")