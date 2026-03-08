def turnRight():
    turn_left()
    turn_left()
    turn_left()
    
def buildTower():
    move()
    turn_left()
    
    for _ in range(0, 3):
        put_ball()
        move()
    
    turnRight()

buildTower()
move()
turnRight()
move()
move()
move()
turn_left()

buildTower()