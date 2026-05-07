food= input("Enter food of your choice:",)
match food:
    case "meat":
        print("The price is 5k")
    case "rice":
        print("The price is 4k")
    case "Tacos":
        print("The price is 3k")
    case "salad":
        print("The price is 2k")
    case "french fries":
        print("The price is 6k")
    case _:
        print("not available")
