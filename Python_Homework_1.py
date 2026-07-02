# Amazon Fulfillment Centre (Array)

belt = [""] * 8

while True:
    print("\n1. Add Product")
    print("2. Check Slot")
    print("3. Find Product")
    print("4. Update Slot")
    print("5. Check if Belt is Full")
    print("6. Display Belt")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        slot = int(input("Enter slot (0-7): "))
        if belt[slot] == "":
            belt[slot] = input("Enter product: ")
        else:
            print("Slot already occupied.")

    elif ch == 2:
        slot = int(input("Enter slot (0-7): "))
        if belt[slot] == "":
            print("Slot is empty.")
        else:
            print("Product:", belt[slot])

    elif ch == 3:
        p = input("Enter product to find: ")
        if p in belt:
            print("Found at slot", belt.index(p))
        else:
            print("Product not found.")

    elif ch == 4:
        slot = int(input("Enter slot (0-7): "))
        belt[slot] = input("Enter new product: ")
        print("Updated successfully.")

    elif ch == 5:
        if "" not in belt:
            print("Belt is Full")
        else:
            print("Belt is Not Full")

    elif ch == 6:
        print(belt)

    elif ch == 7:
        break

    else:
        print("Invalid Choice")