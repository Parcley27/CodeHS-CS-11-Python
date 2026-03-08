"""
def countBalls():
    ballCount = 0
    
    while balls_present():
        ballCount += 1
        take_ball()
    
    return ballCount

move()

for _ in range(2 * countBalls()):
    put_ball()
    
turn_around()
move()
turn_around()

"""

move()

while balls_present():
    take_ball()
    move()
    put_ball()
    turn_around()
    move()
    turn_around()
    
move()

while balls_present():
    take_ball()
    turn_around()
    move()
    put_ball()
    put_ball()
    turn_around()
    move()

turn_around()
move()
move()
turn_around()