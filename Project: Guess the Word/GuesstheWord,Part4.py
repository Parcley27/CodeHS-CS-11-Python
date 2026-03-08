import random

words = ["myword", "swift", "python", "javascript"]
secret_word = random.choice(words)

dashes = "-" * len(secret_word)
guesses_left = 10

def get_guess():
    return input("Guess a letter: ").lower()

def update_dashes(current, letter):
    return "".join(
        secret_word[i] if secret_word[i].lower() == letter else current[i]
        for i in range(len(secret_word))
        
    )

print("You have 10 guesses to guess the secret word.\n")
#print(f"{dashes}\n")

while guesses_left > 0:
    print(f"{guesses_left} incorrect guesses left.")
    print(f"{dashes}")

    letter = get_guess()

    if letter in secret_word.lower():
        print("That letter is in the secret word.")
        
    else:
        print("That letter is not in the secret word.")
        guesses_left -= 1  # Deduct only for incorrect guesses

    dashes = update_dashes(dashes, letter)

    if dashes == secret_word: break  # User wins

    print()

print()

if dashes == secret_word:
    print(f"Congrats! You win. The word was: {secret_word}")
    
else:
    print(f"You lose! The word was: {secret_word}")