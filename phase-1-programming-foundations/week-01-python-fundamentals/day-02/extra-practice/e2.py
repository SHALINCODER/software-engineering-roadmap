num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))


if num2 != 0:
    print(f'''
    ---------RESULT---------
    Number1 + Number2 = {(num1 + num2):.2f}
    Number1 - Number2 = {(num1 - num2):.2f}
    Number1 * Number2 = {(num1 * num2):.2f}
    Number1 / Number2 = {(num1 / num2):.2f}
    ------------------------
    ''')

else:
    print("Division is not possible because the second number is zero.")