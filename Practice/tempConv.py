#Temperature Converter

unit = input("Is this temperature in (C)elsius or (F)ahrenheit? ")
temp = float(input("Enter the temperature: "))

if unit == "C" or unit == "c":
    converted_temp = (temp * 9/5) + 32
    print(f"{temp}°C is equal to {converted_temp:.2f}°F")

elif unit == "F" or unit == "f":
    converted_temp = (temp - 32) * 5/9
    print(f"{temp}°F is equal to {converted_temp:.2f}°C")

else:
    print(f"Error: Invalid unit '{unit}'")