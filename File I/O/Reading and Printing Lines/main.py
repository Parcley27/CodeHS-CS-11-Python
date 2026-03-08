# Save name of file in a variable
file_name = "data.txt"

# 2. Open the file using open() 
file = open(file_name, "r")

# Use a loop to read and print each line from the file using `readline()`.
line = file.readline()
while line:
    # Make sure to strip any newline characters and display the lines without extra whitespace.
    line = line.strip()
    print(line)
    line = file.readline(5)

# Close the file after reading.
file.close()

print("asdf")

with open("data.txt", "r") as file:
    line = file.readline()
    
    while line:
        print(line.strip())
        
        line = file.readline()