import math

a = float(input("Enter the length of side a: "))
b = float(input("Enter the length of side b: "))
c = math.hypot(a, b)
# c = math.sqrt(pow(a, 2) + pow(b, 2))   This is another way to calculate the hypotenuse using the Pythagorean theorem
print(f"The length of the hypotenuse is: {round(c, 2)}")