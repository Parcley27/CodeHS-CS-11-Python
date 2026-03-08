import random

print("Game of Pig")

score = 0

turnNumber = 0
hasWon = False

while not hasWon:
    currentScore = 0
    turnNumber += 1
    print("\nTURN " + str(turnNumber) + "\n")
    print("Your current score is " + str(score) + "\n")
    
    while True:
        action = input("Would you like to roll or save your score?\n")
        #action = "r"

        if action.lower() == "roll" or action.lower() == "r":
            print("\nRolling...")
            
            roll = random.randrange(1, 7)
            print("You rolled a " + str(roll))
            
            if roll == 1:
                currentScore = 0
                
                print("Round score reset to 0!")
            
            else:
                currentScore += roll
                
                print(f"Your score this round is {currentScore}")

                if score + currentScore > 100:
                    score += currentScore
                    hasWon = True
                    
                    break
            
            print(f"Your current score is {score + currentScore}\n")

        
        elif action.lower() == "save" or action.lower() == "s":
            score += currentScore
            break
        
        else:
            print("Invalid input, please try again.\n")

print(f"\nYou won in {turnNumber} turns, with a final score of {score}")