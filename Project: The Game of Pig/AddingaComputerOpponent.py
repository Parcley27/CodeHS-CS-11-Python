import random

class GameResult:
    def __init__(self, winner, score, turnsTaken):
        self.winner = winner
        self.score = score
        self.turnsTaken = turnsTaken
        
def turnResult(score, isComputer = False):
    pointsThisRound = 0
    
    if not isComputer:
        while True:
            action = input("Roll or save?\n").lower()
            
            if action == "roll" or action == "r":
                print("\nRolling...")
                
                roll = random.randrange(1, 7)
                print("You rolled a " + str(roll))
                
                if roll == 1:
                    score = 0
                    pointsThisRound = 0
                    
                    print("Score reset to 0!\n")
                
                else:
                    score += roll
                    pointsThisRound += roll
                    
                    print("Points scored this round: " + str(pointsThisRound))
                    print("Your current score is " + str(score) + "\n")
                    
                    if score > 100: break

            elif action == "save" or action == "s":
                print("Player's points saved at " + str(score))
                
                break
            
            else:
                print("Invalid input, please try again\n")
    
    else:
        while pointsThisRound <= 15:
            roll = random.randrange(1, 7)
            
            if roll == 1:
                score = 0
                pointsThisRound = 0
            
            else:
                score += roll
                pointsThisRound += roll

    return score

def gameOfPig():
    playerScore = 0
    computerScore = 0
    
    turnsTaken = 0
    
    while playerScore < 100 and computerScore < 100:
        turnsTaken += 1
        
        print("TURN " + str(turnsTaken))
        
        print("\nPlayer's Turn\n")
        playerScore = turnResult(playerScore)
        
        print("\nComputer's Turn\n")
        computerScore = turnResult(computerScore, True)
        print("The computer is at " + str(computerScore) + " points")
    
    # This way if both go over 100 it's who ever goes the highest, 
    # biasing towards the computer (the casino always wins)
    if playerScore > computerScore:
        winningPlayer = "Player"
        winningScore = playerScore
    
    else:
        winningPlayer = "Computer"
        winningScore = computerScore

    return GameResult(winningPlayer, winningScore, turnsTaken)
    
print(".xX GAME OF PIG Xx.\n")
game = gameOfPig()

print(f"\n{game.winner} won with {game.score} points in {game.turnsTaken} turns!")