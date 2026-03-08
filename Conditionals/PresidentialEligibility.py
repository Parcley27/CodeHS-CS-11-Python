age = int(input("Age: "))

birthplaceIsUS = True if input("Born in the US? (y/n) ") == "y" else False

yearsOfUSResidency = int(input("Years of US residency: "))

if age >= 35 and birthPlaceIsUS and yearsOfUsResidency >= 14:
    print("You are eligible to run for president!")

else:
    print("You are not eligible to run for president.")