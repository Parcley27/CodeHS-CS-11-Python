# Opening the file in read mode
file = open("example.txt", "r")

# Read the all contents of file
contents = file.read()

# Close the file
file.close()

# Display the read characters
print("File contents:", contents)