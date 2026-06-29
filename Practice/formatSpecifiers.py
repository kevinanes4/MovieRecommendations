# format specifiers = {:flags} format a vlue based on what flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center justify
# :+ = use a plus sign to indicate positive value
# := = place the sign to the leftmost position
# :  = insert a space before positive numbers
# :, = comma separator

price1 = 3.14159
price2 = -987.65
price3 = 12.34

print(f"Price 1 is : ${price1:.2f}")
print(f"Price 2 is : ${price2:.2f}")
print(f"Price 3 is : ${price3:.2f}")