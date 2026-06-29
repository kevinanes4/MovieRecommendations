#Python weight converter

weight = float(input("Enter the weight: "))
unit = input("Is the weight in (L)bs or (K)g? ")

if unit == "L" or unit == "l":
    converted_weight = weight * 0.453592
    print(f"{weight} lbs is equal to {converted_weight:.2f} kg")

elif unit == "K" or unit == "k":
    converted_weight = weight / 0.453592
    print(f"{weight} kg is equal to {converted_weight:.2f} lbs")
    
else:
    print(f"Error: Invalid unit '{unit}'")