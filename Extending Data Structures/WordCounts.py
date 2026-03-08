wordLog = {}

for word in input("Please provide some text: ").split():
    if word in wordLog:
        wordLog[word] += 1
    
    else:
        wordLog[word] = 1
    
print(wordLog)