principal_amount = float(input("Enter the Principal Amount: "))

rate_in_percent = float(input("Enter the Rate in Percentage: "))

time_in_years = float(input("Enter the Time in Years: "))

simple_Interest = (principal_amount * rate_in_percent * time_in_years) / 100

total_amount = simple_Interest + principal_amount

print(f"Simple Interest is: {simple_Interest:.2f}")
print(f"Total Amount is: {total_amount:.2f}")