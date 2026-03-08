fileName = "story.txt"
story = open(fileName, "r")

line = story.readline()
lineCount = 0

while line:
    print(line.strip())
    lineCount += 1
    
    line = story.readline()

story.close

print(lineCount)