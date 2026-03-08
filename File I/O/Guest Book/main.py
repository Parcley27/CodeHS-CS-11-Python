name = input("Enter your name: ")
message = input("Enter your message: ")

file = open("guest_book.txt", "a")

file.write("Name: " + name + ", Message: " + message)

file.close()
print("Thank you! Your entry has been recorded.")