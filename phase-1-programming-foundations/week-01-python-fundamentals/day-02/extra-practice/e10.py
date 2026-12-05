a = 10
b = 20
c = 30

eq1 = (a + b) * c  #bracket priroty is high so a+b happens first and then multiplied with c
eq2 = a + b * c        # here since b*c priroity is higher so b*c and then result value is plus with a 
eq3 = (a ** 2) + (b ** 2)

print(f"{eq1} {eq2} {eq3}")