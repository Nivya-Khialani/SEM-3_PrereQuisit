# GPS Navigation System (Backtracking)

back_stack = []
forward_stack = []
current = "Home"

while True:
    print("\nCurrent Place:", current)
    print("1. Visit New Place")
    print("2. Go Back")
    print("3. Go Forward")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        place = input("Enter new place: ")
        back_stack.append(current)
        current = place
        forward_stack.clear()

    elif ch == 2:
        if len(back_stack) == 0:
            print("No previous place")
        else:
            forward_stack.append(current)
            current = back_stack.pop()

    elif ch == 3:
        if len(forward_stack) == 0:
            print("No forward place")
        else:
            back_stack.append(current)
            current = forward_stack.pop()

    elif ch == 4:
        break

    else:
        print("Invalid Choice")