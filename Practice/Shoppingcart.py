# Exercise 2 Shopping Cart Program
item = input("What item would you like to buy?: ") #This will prompt the user to enter the item they want to buy and store the input in the variable 'item'
price = float(input("What is the price of the item?: ")) #This will prompt the user to enter the price of the item and store the input in the variable 'price'
quantity = int(input("How many items would you like to buy?: ")) #This will prompt the user to enter the quantity of the item they want to buy and store the input in the variable 'quantity'

total = price * quantity #This will calculate the total cost of the items by multiplying the price and quantity variables together and store the result in the variable 'total'

print(f"You have bought {quantity} x {item}/s")
print(f"Your total is: ${total}") #This will print the total cost of the items to the console