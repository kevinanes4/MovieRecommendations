#input() = A function that prompts the user to enter data. 
# Returns the data as a string

name = input("What is your name?: ") #This will prompt the user to enter their name and store the input in the variable 'name'
age = int(input("How old are you?: ")) #This will prompt the user to enter their age and store the input in the variable 'age'

age = age + 1 #This will add 1 to the age variable

print(f"Hello {name}!") #This will print a greeting message with the user's name
print("Happy Birthday!") #This will print a birthday message
print(f"You are {age} years old") #This will print a message with the user's age