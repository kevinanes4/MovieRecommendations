
#Strings - Text and are in quotes
first_name = "Kevin"
food = "pizza"
email = "kevin123@gmail.com"
print(f"Hello {first_name}")
print(f"You like {food}")
print(f"Your email is: {email}")

#Integers - Whole Numbers
age = 26
quantity = 3
num_of_students = 30

print(f"You are {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {num_of_students} students")

#Floats - Decimal Numbers
price = 10.99
gpa = 3.2
distance = 5.5

print(f"The price is ${price}")
print(f"Your GPA is {gpa}")
print(f"You ran {distance} miles")

#Booleans - True or False - First letter is capitalized - Binary values
is_student = False
for_sale = False
is_online = True

if is_online:
    print("You are online")
else:
    print("You are offline")

if for_sale:
    print("This item is for sale")

else:
    print("This item is not available for sale") 

if is_student:
    print("You are a student")

else:
    print("You are not a student")


print(f"Are you a student? {is_student}")