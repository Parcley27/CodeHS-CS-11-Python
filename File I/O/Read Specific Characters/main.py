# Opening the file in read mode
file = open("example.txt", "r")

# Specifying the number of characters to read
num_chars = 5

# Read the characters from the file
data = file.read(num_chars)

# Close the file
file.close()

# Display the read characters
print("Read characters: " + data)