"""
This program asks the user for ten numbers. It then reports the total of the
ten numbers.
"""

# Variable to keep track of the running total
total = 100

# Ask the user for a value and add to total
for i in range(3):
    next = int(input("Enter a number: "))
    total -= next

# Report the result
print("Sum: " + str(total))