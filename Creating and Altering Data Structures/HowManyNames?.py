names = []

nameCount = int(input("Number of names: "))

for _ in range(nameCount):
    names.append(input("Name: "))

print("First name: " + names[0])
print("Middle names: " + str(names[1 : -1]))
print("Last name: " + names[-1])