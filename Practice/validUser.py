# Validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits
# 4. username must not contain special characters

username = input("Enter your username: ")
special_characters = "!@#$%^&*()_+-=[]{}|;':\",.<>/?`~"

if len(username) > 12:
    print("Username must be no more than 12 characters.")
elif " " in username:
    print("Username must not contain spaces.")
elif username.isdigit():
    print("Username must not contain digits.")
elif any(char in special_characters for char in username):
    print("Username must not contain special characters.")
else:
    print(f"Welcome, {username}!")