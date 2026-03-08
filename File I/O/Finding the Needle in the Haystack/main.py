file = open("haystack.txt", "r")

lines = file.readlines()

file.close()

middle = int(len(lines) / 2)
print(lines[middle])