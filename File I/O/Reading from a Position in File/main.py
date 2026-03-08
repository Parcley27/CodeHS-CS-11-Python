# Open the file in read mode
file = open("data.txt", "r")

# Move the file pointer to the 10th character position
file.seek(10)

# Read and print the contents from the current position
content = file.read()
print(content)

# Close the file
file.close()