num1 = int(input("Enter your number 1:"))
num2 = int(input("Enter your number 1:"))
num3 = int(input("Enter your number 1:"))

if num1 > num2 and num1 > num3:
    print(f'{num1} is the largest number among all!')

elif num2 > num1 and num2 > num3:
    print(f'{num2} is the largest number among all!')

elif num3 > num2 and num3 > num1:
    print(f'{num3} is the largest number among all!')


else:
    print("Invalid Numbers!!!")