obtained_marks = int(input("Enter your marks obtained: "))
total_marks = int(input("Enter your Total Marks: "))

if total_marks != 0:
    percentage = (obtained_marks/total_marks) * 100
    print(f"Percentage: {percentage:.2f}")

else:
    print("The Total Marks can't be zero")