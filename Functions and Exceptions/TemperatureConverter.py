# Write your function for converting Celsius to Fahrenheit here.
# Make sure to include a comment at the top that says what
# each function does!

def f(c):
    return (c * 1.8) + 32
    

# Now write your function for converting Fahrenheit to Celsius.

def c(f):
    return (f - 32) / 1.8


# Now change 0C to F:
print(f(0))

# Change 100C to F:
print(f(100))

# Change 40F to C:
print(c(40))

# Change 80F to C:
print(c(80))