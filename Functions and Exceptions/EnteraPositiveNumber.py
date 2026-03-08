def retrieve_positive_number():
    return input("Enter a positive number: ")

isPositive = False

while not isPositive:
    try:
        userInput = int(retrieve_positive_number())
        
        if userInput > 0 :
            print(userInput)
            isPositive = True
        
        else:
            print("Must be positive")

    except ValueError:
        print("Invalid input")