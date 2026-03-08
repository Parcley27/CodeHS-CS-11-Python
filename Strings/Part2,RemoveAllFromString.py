def remove_all_from_string(string, removing):
    output = ""
    
    while removing in string:
        startIndex = string.find(removing)
        
        first = string[: startIndex]
        end = string[startIndex + len(removing) : ]
        
        string = first + end
    
    return string

startingString = input("String: ")
charactersToRemove = input("Characters to remove: ")

print(remove_all_from_string(startingString, charactersToRemove))