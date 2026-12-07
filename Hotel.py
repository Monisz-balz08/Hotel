
print("===== HOTEL MANAGEMENT SYSTEM =====")

rooms = 10
customers = []

while True:
    print("\n1. View Rooms")
    print("2. Book Room")
    print("3. Check Out")
    print("4. View Customers")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            booked = len(customers)
            print("Total Rooms:", rooms)
            print("Booked Rooms:", booked)
            print("Available Rooms:", rooms - booked)

        elif choice == 2:
            if len(customers) < rooms:
                name = input("Enter customer name: ")

                customers.append(name)

                print("Room booked successfully!")
                print("Customer Name:", name)

            else:
                print("Sorry! No rooms available.")

        elif choice == 3:
            name = input("Enter customer name for checkout: ")

            if name in customers:
                customers.remove(name)
                print("Checkout successful!")
            else:
                print("Customer not found!")

        elif choice == 4:
            print("\nCurrent Customers:")

            if customers:
                for customer in customers:
                    print("-", customer)
            else:
                print("No customers currently.")

        elif choice == 5:
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice! Try again.")

    except ValueError:
        print("Please enter a valid number!")
