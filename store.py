products = []
n = int(input("Enter the number of products: "))

for i in range(n):
    name = input(f"Enter the name of product {i + 1}: ")
    price = int(input(f"Enter the price of {name}: Rs. "))
    products.append((name, price))

total = 0

for name, price in products:
    print(f"{name}: Rs. {price}")
    total += price

print(f"Total payable amount: Rs. {total}")
print("hi")
