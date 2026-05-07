Traffic_light= input("Enter the color representing a traffic:",)
match Traffic_light:
    case "Red" | "red":
        print("Please stop the vehicle!")
    case "Yellow" | "yellow":
        print ("Please Go Slow")
    case "Green" | "green":
        print("Please Start Moving")
    case _:
        print("You entered the invalid input!")