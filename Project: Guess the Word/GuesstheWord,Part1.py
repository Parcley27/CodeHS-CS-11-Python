secretWord = "MyWord"

guesses = 0

print("You have 10 guesses.\n")

while guesses < 10:
    letter = input("Guess a letter: ").lower()
    
    print(f"""You have {9 - guesses} guesses left!""")
    
    if len(letter) == 1:
        if letter in secretWord.lower():
            print("That letter is in the secret word.")
        
        else:
            print("That letter is not in the secret word.")
        
        guesses += 1
    
    else:
        print("Please guess only one character at a time!")
    
    print()