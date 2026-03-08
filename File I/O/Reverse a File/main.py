with open("story.txt", "r") as infile:
    infile.seek(0, 2)
    position = infile.tell()
    
    with open("reversed.txt", "w") as outfile:
        while position > 0:
            position -= 1
            infile.seek(position)
            char = infile.read(1)
            outfile.write(char)