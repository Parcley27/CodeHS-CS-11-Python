while front_is_clear():
    move()

turn_left()

while front_is_clear():
    if not right_is_clear():
        put_ball()
    
    move()

put_ball()