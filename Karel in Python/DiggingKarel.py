def turnRight():
    turn_left()
    turn_left()
    turn_left()
    
def turnAround():
    turn_left()
    turn_left()

def bury_ball():
    move()
    move()
    
    turnRight()
    
    move()
    move()
    move()
    
    put_ball()
    
    turnAround()
    
    move()
    move()
    move()
    
    turnRight()
    
    move()

for _ in range(0, 3):
    bury_ball()