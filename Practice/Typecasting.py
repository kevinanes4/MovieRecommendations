#Typecasting = converting one data type into another data type - int(), float(), str(), bool() 

name = "Kevin Anes"
age = 26
gpa = 3.2
is_student = True

gpa = int(gpa) #Converting float to int - This will round down the number

print(gpa)

age = str(age) #Converting int to string
age += "1" #This will concatenate the string instead of adding the numbers together
print(age)

name = bool(name) #Converting string to boolean - This will return True because the string is not empty
print(name)