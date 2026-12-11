print("Crust & Crave Pizza")
while True:
    print("---select your order---")
    print("1. Sandwich")
    print("2. Pizza")
    print("3. Burger")
    print("4. Exit")
    order = int(input("Enter your order number: "))
    if order == 1:
        print("select sandwich type")
        print("1. Chicken Sandwich")
        print("2. Veggie Sandwich")
        sandwich_type = int(input("Enter your sandwich type number: "))
        if sandwich_type == 1:
            print("You have selected Chicken Sandwich.")
        elif sandwich_type == 2:
            print("You have selected Veggie Sandwich.")
    elif order == 2:
        print("select pizza type")
        print("1. Margherita Pizza")
        print("2. Pepperoni Pizza")
        pizza_type = int(input("Enter your pizza type number: "))
        if pizza_type == 1:
            print("You have selected Margherita Pizza.")
        elif pizza_type == 2:
            print("You have selected Pepperoni Pizza.")

    elif order == 3:
        print("select burger type")
        print("1. Beef Burger")
        print("2. Veggie Burger")
        burger_type = int(input("Enter your burger type number: "))
        if burger_type == 1:
            print("You have selected Beef Burger.")
        elif burger_type == 2:
            print("You have selected Veggie Burger.")

    elif order == 4:
        print("Thank you for visiting Crust & Crave Pizza!")
        break

    else:
        print("Invalid order number. Please select a valid option.")
