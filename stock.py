stocks = {
    "apple": 180,
    "tesla": 250,
    "google": 200
}

name = input("Enter stock name: ").lower()
quantity = int(input("Enter quantity: "))

if name in stocks:
    total = stocks[name] * quantity
    print("Total price is:", total)
else:
    print("Stock not available")