playingGame = True

def madLibs():
    nouns = []
    adjectives = []
    verbs = []
    adverbs = []
    
    print("")

    nouns.append(input("Enter a noun (person/place/thing): "))
    nouns.append(input("Enter another noun: "))
    
    adjectives.append(input("Enter an adjective (noun descriptor): "))
    adjectives.append(input("Enter another adjective: "))
    
    verbs.append(input("Enter a verb (action): "))
    verbs.append(input("Enter another verb: "))
    
    adverbs.append(input("Enter an adverb (verb descriptor): "))

    story = f"""
Once upon a time, there was a {adjectives[0]} {nouns[0]} who 
loved to {verbs[0]} {adverbs[0]}. One day, this {adjectives[1]}
{nouns[0]} found a magical {nouns[1]} and decided to 
{verbs[1]} with it. And from that day on, their 
life was never the same!
"""

    print("\nHere's your Mad Libs story:")
    print(story)

print("Welcome to Mad Libs!")

while playingGame:
    madLibs()
    
    playingGame = True if input("Would you like to play again? (y/n) ") == "y" else False
    
    if not playingGame:
        print("Thank you for playing, goodbye!")