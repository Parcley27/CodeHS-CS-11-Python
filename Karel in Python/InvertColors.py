"""
This program has Karel invert colors
"""

red = color["red"]
blue = color["blue"]

for _ in range(10):
    if color_is(red):
        paint(blue)
    
    else:
        paint(red)
    
    if front_is_clear():
        move()