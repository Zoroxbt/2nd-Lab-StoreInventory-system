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

def view_items():
    if len(inventory) == 0:
        print("Inventory is empty.")
    else:
        print("--- INVENTORY LIST ---")

        for item in inventory:
            print("Name:", item["name"])
            print("Price:", item["price"])
            print("Quantity:", item["quantity"])
            print("-------------------")
            
