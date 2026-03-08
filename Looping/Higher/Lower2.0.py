my_float = 3.3312

# Your code here...

while True:
    roundedTarget = round(my_float, 2)
    
    playerGuess = round(float(input("Enter a guess: ")), 2)
    
    if playerGuess < roundedTarget:
        print("Too low!")
    
    elif playerGuess > roundedTarget: 
        print("Too high!")
    
    else:
        print("Correct!")
        break