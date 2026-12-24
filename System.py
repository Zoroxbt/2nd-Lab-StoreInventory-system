def add_item():
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    quantity = int(input("Enter item quantity: "))
    
    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    inventory.append(item)
    print("Item added successfully!")

    
