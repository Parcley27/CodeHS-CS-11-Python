names = []

for _ in range(5):
    names.append(input("Enter name: ").split()[-1])
    
names.sort()
print(names)