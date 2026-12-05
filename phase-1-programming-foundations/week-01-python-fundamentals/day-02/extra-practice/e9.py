amount_in_inr = float(input("Enter the amount in INR: "))
conversion_rate = float(input("Enter the conversion rate: "))

converted_amount = amount_in_inr * conversion_rate

print(f"Original Amount: ₹{amount_in_inr:.2f}")
print(f"Converted Amount: {converted_amount:.2f}")