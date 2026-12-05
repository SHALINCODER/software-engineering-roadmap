item1 = float(input("Enter the Price of Item 1: "))
item2 = float(input("Enter the Price of Item 2: "))
item3 = float(input("Enter the Price of Item 3: "))

sub_total = item1 + item2 + item3
tax_percentage = int(input("Enter the percentage for tax: "))
tax = sub_total * (tax_percentage/100)
total = sub_total + tax

print(f"Subtotal: ₹{sub_total:.2f}")
print(f"Tax: ₹{tax:.2f}")
print(f"Total: ₹{total:.2f}")