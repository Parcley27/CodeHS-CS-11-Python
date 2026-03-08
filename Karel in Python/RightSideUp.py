# Turn left a given amout of times
def turn(times):
    for _ in range(times):
        turn_left()

# If facing south turn once
if facing_south():
    turn(1)
 
# Otherwise twice   
else :
    turn(2)