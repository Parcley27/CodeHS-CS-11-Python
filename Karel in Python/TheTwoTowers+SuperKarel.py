# This has karel build two towers, with three balls in each tower.
# Should be the same program with turn_right and turn_around removed.

# Build a single tower of balls 
def buildTower():
    move()
    turn_left()
    
    # Place 3 balls to build the tower
    for _ in range(0, 3):
        put_ball()
        move()
    
    turn_right()

buildTower()
move()
turn_right()
move()
move()
move()
turn_left()

buildTower()