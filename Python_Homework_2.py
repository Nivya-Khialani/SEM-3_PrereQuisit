# Toll Plaza Simulation (Circular Queue)

size = 5
queue = [None] * size
front = -1
rear = -1

while True:
    print("\n1. Vehicle Enter")
    print("2. Vehicle Exit")
    print("3. Display Queue")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        vehicle = input("Enter vehicle number: ")

        if (rear + 1) % size == front:
            print("Queue is Full")

        else:
            if front == -1:
                front = 0
                rear = 0
            else:
                rear = (rear + 1) % size

            queue[rear] = vehicle
            print("Vehicle Added")

    elif ch == 2:
        if front == -1:
            print("Queue is Empty")

        else:
            print("Vehicle Passed:", queue[front])

            if front == rear:
                front = -1
                rear = -1
            else:
                front = (front + 1) % size

    elif ch == 3:
        if front == -1:
            print("Queue is Empty")

        else:
            i = front
            print("Vehicles:")
            while True:
                print(queue[i])
                if i == rear:
                    break
                i = (i + 1) % size

    elif ch == 4:
        break

    else:
        print("Invalid Choice")