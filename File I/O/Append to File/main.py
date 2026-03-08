# Open the file in append mode
file = open("data.txt", "a")

# Write data to the file
file.write("New line 1\n")
file.write("New line 2\n")
file.write("New line 3")

# Close the file
file.close()