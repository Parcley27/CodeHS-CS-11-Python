BREAK = -1
def init():
    return input("Enter an initial word for the word ladder\n")
def nextChar():
    
    returnValue = input("Enter a char: ")
    
    while(returnValue.isupper()):
        print("Character must be a lowercase letter!")
        
        returnValue = input("Enter a char: ")
    
    while(len(returnValue) > 1):
        print("Must be exactly one character!")
        
        returnValue = input("Enter a char: ")
        
    return returnValue
    
def nextIndex(word):
    invalid = True
    
    while(invalid):
        try:
            returnValue =  int(input("Enter an index to modify (-1 to quit): "))
            
            if(returnValue < -1 or returnValue > len(word)):
                print("Invalid index")
            else:
                invalid = False
                return returnValue
            
        except ValueError:
            print("ValueErr: Index must be of type 'int'.")
            
initState = init()
_init = initState
*index = nextIndex(*init)

while(_index != BREAK):
    *init = *init[0 : *index] + nextChar() + *init[_index + 1 : len(_init)]
    print(_init)
    
    *index = nextIndex(*init)