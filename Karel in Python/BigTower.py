# This program draws a big tower from Karel's starting spot

def turn(times):
    for _ in range(times):
        turn_right()
        

if facing_west():
    turn(1)

elif facing_south():
    turn(2)

elif facing_east():
    turn(3)

while front_is_clear():
    put_ball()
    move()

put_ball()