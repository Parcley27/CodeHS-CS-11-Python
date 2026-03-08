status = input("Are you an administrator, teacher, or student? ")

if status == ("teacher" or "administrator"):
    print("Administrators and teachers get keys!")

elif status == "student":
    print("Students do not get keys!")

else:
    print("You can only be an administrator, teacher, or student!")