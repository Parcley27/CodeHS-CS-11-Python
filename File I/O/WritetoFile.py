# Open the file in write mode
file = open("output.txt", "w")

# Write data to the file
file.write("Hello, World!\n")
file.write("This is a sample text.")

# Close the file
file.close()

# Open the file in read mode
file = open("output.txt", "r")

# Read and print the contents of the file
file_contents = file.read()
print(file_contents)

# Close the file
file.close()