# Python compound interest calculator

principal = 0
rate = 0 
time = 0


while principal <= 0:
    principal = float(input("Enter the principle amount: "))
    if principal <= 0:
        print("Please enter a positive value for the principal amount.")

while rate <= 0:
    rate = float(input("Enter the interest rate (as a decimal): "))
    if rate <= 0:
        print("Please enter a positive value for the interest rate.")

while time <= 0:
    time = float(input("Enter the time (in years): "))
    if time <= 0:
        print("Please enter a positive value for the time.")

total = principal * (1 + rate/100) ** time
print(f"The total amount after {time} years is: ${total:.2f}")