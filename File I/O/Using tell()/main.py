# Open the file in read mode
file = open("example.txt", "r")

# Read the first line from the file
line = file.readline()

# Get the current position of the file pointer
position = file.tell()

print("Current position:", position)

# Close the file
file.close()