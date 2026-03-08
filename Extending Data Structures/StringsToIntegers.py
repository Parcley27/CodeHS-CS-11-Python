list_of_strings = ["a", "2", "7", "zebra"]

def safe_int(strings):
    try:
        return int(strings)
    except ValueError:
        return 0
        
print([safe_int(x) for x in list_of_strings])