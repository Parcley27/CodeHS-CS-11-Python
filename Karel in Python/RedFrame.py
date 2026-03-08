"""
 This program has Karel paint a red
 frame around the edge of the world.
"""

""" 
 Paints a red row starting at Karel's starting
 position and ending at the next wall.
 
"""

red = color["red"]

def paint_red_row():
    while front_is_clear():
        paint(red)
        move()
    paint(red)

for i in range(4):
    paint_red_row()
    turn_left()