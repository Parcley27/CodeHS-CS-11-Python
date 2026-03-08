"""
 This program has Karel paint a checkerboard
"""

red = color["red"]
black = color["black"]

# Paint a row of squares
def paintRow():
    for _ in range(4):
        paint(black)
        move()
        paint(red)
        
        if front_is_clear():
            move()
        
        
for _ in range(8):
    paintRow()
    
    if facing_east():
        turn_left()
        move()
        turn_left()
    
    else:
        turn_right()
        
        if front_is_clear():
            move()
        
        turn_right()

turn_right()

for _ in range(7):
    move()

turn_left()