"CAFE MANAGEMENT SYSTEM"
menu = {"1":("pizza", 250),
         "2":("burger", 150), 
         "3":("pasta", 200), 
         "4":("sandwich", 100), 
         "5":("coffee", 50),
         "6":("tea", 30),
         "7":("ice cream", 80)}
print("Welcome to the BEYOND CAFE")
print("MENU:")
for item in menu:
    print(item,".", menu[item][0], "₹", menu[item][1])
order_total = 0

key = input("Enter the item number you want to order: ")
if key in menu:
        order_total += menu[key][1]
        print(f"your item {menu[key][0]} has been added to your order")
        
else:
        print("Invalid item number. Please try again.")
        
another_order = input("Do you want to order another item? (yes/no): ")
if another_order.lower() == "yes":
            key1 = input("Enter the item number you want to order: ")
if key1 in menu:
            order_total += menu[key1][1]
            print(f"your item {menu[key1][0]} has been added to your order")
           
else:
            print("Invalid item number. Please try again.")
print(f"the totol amount of item is {order_total}")



