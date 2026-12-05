import math

radius = float(input("Enter the radius: "))
PI = math.pi


area_of_circle = PI * (radius **2)

circumference_of_circle = 2 * PI * radius

print(f'The Area of Circle: {area_of_circle}')
print(f'The Circumference of Circle: {circumference_of_circle}')