"""
This program asks the user for three ingredients,
three amounts, and a number of servings, and
determines how much of each ingredient is needed
to serve the specified number of servings.
"""

# Write program here...
ingredient1 = input("Enter ingredient 1: ")
ounces1 = float(input(f"Ounces of {ingredient1}: "))

ingredient2 = input("Enter ingredient 2: ")
ounces2 = float(input(f"Ounces of {ingredient2}: "))

ingredient3 = input("Enter ingredient 3: ")
ounces3 = float(input(f"Ounces of {ingredient3}: "))

servings = int(input("Number of servings: "))

total_ounces1 = ounces1 * servings
total_ounces2 = ounces2 * servings
total_ounces3 = ounces3 * servings

print(f"\nTotal ounces of {ingredient1}: {total_ounces1}")
print(f"Total ounces of {ingredient2}: {total_ounces2}")
print(f"Total ounces of {ingredient3}: {total_ounces3}")