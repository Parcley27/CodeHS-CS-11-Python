distance = 0

def buildTower():
    turn_left()
    
    for _ in range(3):
        put_ball()
        move()
    
    turn_around()
    
    for _ in range(3):
        move()
    
    turn_left()

while front_is_clear():
    if distance % 2 == 0:
        buildTower()
    
    distance += 1
    move()

if distance % 2 == 0:
    buildTower()