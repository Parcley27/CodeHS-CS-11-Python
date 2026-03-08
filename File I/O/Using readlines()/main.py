# Open the file in read mode
file = open("data.txt", "r")

# Read all lines from the file using readlines()
lines = file.readlines(100)

# Close the file
file.close()

# Iterate through each line and print them
for line in lines:
    print(line.strip())  # Strip the newline character before printing