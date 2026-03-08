fileName = "numbers.txt"

numbers = open(fileName, "r")
sum = 0

line = numbers.readline()

while line:
    sum += int(line)
    
    line = numbers.readline()

numbers.close()

print(sum)