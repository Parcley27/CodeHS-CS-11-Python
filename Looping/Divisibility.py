# Use a while loop here to repeatedly ask the user for
# a denominator for as long as the denominator is 0
# (or, put another way, until the denominator is not
# equal to 0).

numerator = int(input("Enter numerator: "))

denominator = 0

while denominator == 0:
    denominator = int(input("Enter denominator: "))
    
    if denominator == 0:
        print("Denominator cannot be zero, try again!")


if int(numerator / denominator) * denominator == numerator:
    print("Divides evenly!")
else:
    print("Doesn't divide evenly.")