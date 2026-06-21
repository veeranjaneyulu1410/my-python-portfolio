products = { "101": {"name": "Headphones", "price": 500}, "102": {"name": "Laptop",
"price": 45000}, "103": {"name": "Smart Watch", "price": 2500} }
cart = [] 
# A simple list tohold what we buy
print("--- Welcome to Python Store ---")
while True: 
    print("\n1. View Items | 2. Buy Item | 3. Checkout")
    choice = input("What doyou want to do? ")
    if choice == "1":
    # LOGIC: Loop through the dictionary to show options
        for id, item in products.items():
            print(f"ID: {id} | {item['name']} | Rs.{item['price']}")
    elif choice == "2":
        p_id = input("Enter the ID of the product: ")
    # LOGIC: Check if the ID is real before adding
        if p_id in products:
            cart.append(products[p_id])
            print("Added to cart!")
        else:
            print("Sorry, that ID doesn't exist.")
    elif choice == "3":
        total = 0
        print("\n--- YOUR BILL ---")
    # LOGIC: Loop through the cart list and do the math
        for item in cart:
            print(f"{item['name']} : Rs.{item['price']}")
            total = total + item['price']
            print(f"Total to Pay: Rs.{total}")
        break 
    # This stops the loop and closes the app
    else:
        print("Invalid choice, please try again.")
