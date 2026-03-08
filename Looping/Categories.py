for _ in range(3):
    catergory = input("Enter a catergory: ")
    
    catergoryContents = ""
    
    for _ in range(3):
        catergoryContents += input("Enter something in that catergory: ")
        catergoryContents += " "
    
    print(catergory + ": " + catergoryContents)