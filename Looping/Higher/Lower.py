magic_number = 3

# Your code here...

while True:
    playerGuess = int(input("Enter a guess: "))
    
    if playerGuess < magic_number:
        print("Too low!")
    
    elif playerGuess > magic_number: 
        print("Too high!")
    
    else:
        print("Correct")
        break