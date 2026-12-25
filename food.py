food = str(input('what would you like to order?'))
match food:
    case "Pizza" | "Burger":
        print(f"Your order is {food}!")

    case "Pasta":
        print("Your order is Pasta")

    case "Sandwich":
        print("yout order is Sandwich")

    case _:
        print("Sorry we don't have that")