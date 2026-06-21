items = []
prices=[]
# To store names prices = []
# To store cost
print("--- Quick Bill System ---")
print("Type 'q' when you are finished.")
while True:
    name = input("Enter Item Name: ")
# LOGIC: Check for the 'exit code' first
    if name == 'q':
        break
    # LOGIC: converting input to INTEGER so we can do math later!
    price = int(input(f"Enter Price for {name}: "))
    items.append(name)
    prices.append(price)
    #The Receipt Printing
    print("\n" + "="*30)
    # This makes a nice divider line print(" FINAL RECEIPT ")
    print("="*30)
    total = 0 
    for i in range(len(items)):
        print(f"{items[i]} \t : Rs.{prices[i]}")
        total = total + prices[i]
        print("-" * 30)
        print(f"TOTAL: Rs.{total}")
        print("="*30)
