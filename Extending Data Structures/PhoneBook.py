phoneBook = {}

"""
def phoneNumber(number):
    number = list(number)
    safeNumbers = []
    
    for character in number:
        try:
            safeNumber = int(character)
            safeNumbers.append(str(safeNumber))
        
        except ValueError:
            continue
    
    return "".join(safeNumbers)
"""

while True:
    name = input("Name: ")
    
    if name in phoneBook:
        print(phoneBook[name])
    
    elif name == "":
        break
    
    else:
        #phoneBook[name] = phoneNumber(input("Phone number: "))
        phoneBook[name] = input("Phone number: ")
    
print(phoneBook)