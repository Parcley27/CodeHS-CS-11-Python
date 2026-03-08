def cleanSquare():
    if balls_present():
        take_ball()

def cleanRow():
    while front_is_clear():
        cleanSquare()
        
        move()
        
    cleanSquare()
    
    if facing_east():
        direction = "east"
        turn_left()
    
    else:
        direction = "west"
        turn_right()
    
    if front_is_clear():
        move()
    
    if direction == "east":
        turn_left()
    
    else:
        turn_right()
    
for _ in range(25):
    cleanRow()

while not facing_west():
    turn_left()

while front_is_clear():
    move()

turn_left()

while front_is_clear():
    move()