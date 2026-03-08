import sys
import termios
import tty

password = "UserPassword"
remainingAttempts = 3

print("Password Checker\n")

def getPassword(prompt = "Enter your password: "):
    print(prompt, end = "", flush = True)
    
    password = ""
    fileDescriptor = sys.stdin.fileno()
    oldSettings = termios.tcgetattr(fileDescriptor)
    
    try:
        tty.setraw(fileDescriptor)
        
        while True:
            character = sys.stdin.read(1)
            
            # Enter key
            if character in ("\n", "\r"):
                print()
                break
            
            # Backspace key
            elif character == "\x7f":  # Backspace key
                if len(password) > 0:
                    password = password[:-1]
                    # Move cursor back, overwrite with space, and move cursor back again
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
                    
            else:
                password += character
                sys.stdout.write("*")
                sys.stdout.flush()
    
    # In here to avoid needing an except: block     
    finally: 
            termios.tcsetattr(fileDescriptor, termios.TCSADRAIN, oldSettings)
            print()


    return password

# Main logic for assignment criteria
while remainingAttempts > 0:
    passwordAttempt = getPassword("Enter your password: ")
    
    if password == passwordAttempt:
        print("Correct password! Access granted.")
        break
    
    else:
        remainingAttempts -= 1
        print(f"""Incorrect password. You have {remainingAttempts} \
attempt{"s" if remainingAttempts != 1 else ""} left.""")
        
        if remainingAttempts > 0:
            print("Please try again.\n")
            
        else:
            print("Access denied.")