# Conditional expressions = a one-line if statement, format: [on_true] if [expression] else [on_false] (Ternary operator)
                         #Print or assign a value to a variable based on a condition being true or false
                         #X if condition else Y


num = 4
a = 6
b = 7
age = 26
temperature = 18
user_role = "Admin"

#print("Positive") if num > 0 else print("Negative")

#result = "Even" if num % 2 == 0 else "Odd"
#print(result)

#max_num = a if a > b else b
#min_num = a if a < b else b
#print(max_num)
#print(min_num)

#status = "Adult" if age >= 18 else "Minor"
#print(status)

#weather = "Hot" if temperature > 25 else "Cold"
#print(weather)

access_level = "Full Access" if user_role == "Admin" else "Limited Access"
print(access_level)