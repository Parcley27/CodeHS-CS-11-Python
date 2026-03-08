def calculate_area(side_length = 10):
    return side_length ** 2

side = int(input("Enter side length: "))

if side < 1 :
    squareArea = calculate_area()

else :
    squareArea = calculate_area(side)
    

print(f"""The area of a square with sides of length {side} is {squareArea}""")