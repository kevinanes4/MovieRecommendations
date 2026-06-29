#if = Do some code only IF some condition is true
#else = Do some code if the condition is NOT true

age = int(input("Enter your age: "))

if age >= 18 and age < 100:
    print("You are now signed up")

elif age < 0:
    print("You haven't been born yet")

elif age >= 100:
    print("You are too old to sign up")

else:
    print("You must be at least 18 years old to sign up")


response = input("Do you want some food? (y/n): ")

if response == "Y" or response == "y":
    print("Here is some food for you")

else:
    print("No food for you then")


name = input("What is your name? ")

if name == "":
    print("You didn't enter a name")

else:
    print(f"Hello {name}, nice to meet you!")


for_sale = True

if for_sale:
    print("This item is for sale")

else:
    print("This item is not for sale")

