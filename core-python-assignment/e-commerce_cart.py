def calculate(items):
    if not items:
        return "Cart is empty"
    price = sum(items.values())
    if len(items) > 5:
        price *= 0.9   
    return price

items = {}
n = int(input("Enter number of items in cart: "))

for i in range(n):
    item = input(f"Enter item {i+1}: ")
    price1 = int(input(f"Enter price  {item}: "))
    items[item] = price1


result = calculate(items)
print("Total Price:", result)