import random

secret_word = "alphabet"  # Will be randomized in Part 4
dashes = "-" * len(secret_word)
guesses_left = 10

def get_guess():
    return input("Guess a letter: ").lower()

def update_dashes(secret_word, dashes, guess):
    return "".join(
        secret_word[i] if secret_word[i].lower() == guess else dashes[i]
        for i in range(len(secret_word))
        
    )

print("You have 10 guesses to guess the secret word:\n")
#print(f"{dashes}\n")

while guesses_left > 0:
    print(f"{guesses_left} incorrect guesses left.")
    print(f"{dashes}")
    
    letter = get_guess()
    
    if letter in secret_word.lower():
        print("That letter is in the secret word.")
        
    else:
        print("That letter is not in the secret word.")
        guesses_left -= 1  

    dashes = update_dashes(secret_word, dashes, letter)

    if dashes == secret_word: break  

    print()

print()

if dashes == secret_word:
    print(f"Congrats! You win. The word was: {secret_word}")
    
else: print(f"You lose! The word was: {secret_word}")