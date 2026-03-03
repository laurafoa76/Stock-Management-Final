class Products:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def sell(self):
        amount = int(input(f"Enter quantity of sold {self.name}: "))
        if amount <= self.stock:
            self.stock -= amount
            print(f"Sold {amount} {self.name}. Remaining stock: {self.stock}")
        else:
            print(f"Not enough {self.name} in stock!")

# Example
product = Products("product", 1000)
while True:
    print("\n1. Sold product")
    print("2. Check Stock")
    print("3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        product.sell()
    elif choice == "2":
        print(f"product stock: {product.stock}")
    elif choice == "3":
        break
    else:
        print("Invalid choice")