activities = ['Running', 'Swimming', 'Cycling', 'Yoga', 'Dancing']

file = open("activity_log.txt", "w")

for activity in activities:
    file.write(f"{activity}\n")

file.close()