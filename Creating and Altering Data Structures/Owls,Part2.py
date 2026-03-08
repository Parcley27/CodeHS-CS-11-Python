owlCount = 0
owlIndices = []
    
text = input("Enter some text: ")
text = text.split()

for index, word in enumerate(text):
    if "owl" in word.lower():
        owlCount += 1
        owlIndices.append(index)

print(f""" There were {owlCount} words that contained \"owl\"""")
print("They occurred at indices: " + str(owlIndices))