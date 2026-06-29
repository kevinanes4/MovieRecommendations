# Logical Operators in Python = evaluate multiple conditions at the same time (or, and, not)
#               or = at least one condition is true
#               and = all conditions must be true
#               not = reverses the result, returns false if the result is true

#temp = 25
#is_raining = True

#if temp > 35 or temp < 0 or is_raining:
    #print("The outdoor event is cancelled.")

#else:
    #print("The outdoor event is still scheduled.")

temp = 20
is_sunny = False

if temp >= 28 and is_sunny:
    print("It is hot outside.")
    print("It is sunny")

elif temp <= 0 and  is_sunny:
    print("It is Cold outside.")
    print("It is sunny.")

elif temp < 28 and temp > 0 and is_sunny:
    print("It is warm outside.")
    print("It is sunny.")

elif temp <= 0 and not is_sunny:
    print("It is Cold outside.")
    print("It is not sunny.")

elif temp < 28 and temp > 0 and not is_sunny:
    print("It is warm outside.")
    print("It is not sunny.")