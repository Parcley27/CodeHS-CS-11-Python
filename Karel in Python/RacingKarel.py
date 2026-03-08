# This program will have Karel run around the racetrack
# 8 times.

for _ in range(8):
    for _ in range(4):
        put_ball()
        
        while front_is_clear():
            move()
        
        turn_left()