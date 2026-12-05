weight = float(input("Enter Weight in Kgs: "))
height = float(input("Enter Height in metres: "))


bmi = weight / (height**2)
print(f"Your BMI of your height(in metres) {height} and your weight(in kgs) is {bmi:.2f}")