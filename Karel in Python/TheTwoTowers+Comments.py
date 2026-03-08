# Turn right by turing left three times
def turnRight():
    turn_left()
    turn_left()
    turn_left()
    
# Build a tower of balls
def buildTower():
    # Move to tower base location
    move()
    
    # Face up the tower
    turn_left()
    
    # Place a building piece, then move up
    # Repeats 3x
    for _ in range(0, 3):
        put_ball()
        move()
    
    # Face the righ way at the end
    turnRight()

# Build first tower
buildTower()

# Go down the first tower
move()
turnRight()
move()
move()
move()
turn_left()

# Build the second tower
buildTower()