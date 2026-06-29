# while loop = execute some code WHILE some condition remains true


#name = input("Enter your name: ")

#while name == "":
    #print("You didn't enter a name!")
    #name = input("Enter your name: ")


#else:
    #print(f"Hello {name}!")

#age = int(input("Enter your age: "))

#while age < 0:
#    print("You can't be negative years old!")
#    age = int(input("Enter your age: "))

#print(f"You are {age} years old!")

#food = input("What is your favorite food? (q to quit) ")

#while not food == "q":
#    print(f"You like {food}!")
#    food = input("Enter another food you like? (q to quit) ")

#print("You quit the program!")

num = int(input("Enter a number between 1 and 10: "))

while num < 1 or num > 10:
    print(f"{num} is not between 1 and 10, try again!")
    num = int(input("Enter a number between 1 and 10: "))

print(f"Thank you! {num} is between 1 and 10!")