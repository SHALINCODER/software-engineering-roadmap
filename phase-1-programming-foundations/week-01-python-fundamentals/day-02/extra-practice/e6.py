mins = int(input("Enter your Minutes: "))

hours_left = mins // 60
mins_left = mins % 60

print(f"{hours_left} hours and {mins_left} minutes")