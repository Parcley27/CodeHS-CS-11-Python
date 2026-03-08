coordinates = []

def slope(pointA, pointB):
    return (pointA[1] - pointB[1]) / (pointA[0] - pointB[0])

for _ in range(5):
    x = int(input("x: "))
    y = int(input("y: "))
    
    coordinatePair = (x, y)
    
    coordinates.append(coordinatePair)

for i in range(4):
    print(f"""Slope between {coordinates[i]} and {coordinates[i + 1]}: \
    {slope(coordinates[i], coordinates[i + 1])}""")