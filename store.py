products = {}
items = ["Shoes", "Clothes", "Smartphone", "Smart Watch", "Bluetooth Speaker","earpods"]

for item in items:
    price = float(input(f"Enter price for {item}: "))
    products[item] = price

print("Purchased Items:", products)
print(f"Total Purchase Amount: Rs. {sum(products.values()):.2f}")
