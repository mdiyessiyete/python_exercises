sign_ins = ["Ana", "Ben", "Ana", "Carlo", "Ben", "Ana"]

attendees = []
repeaters = []

for name in sign_ins:
    if name not in attendees:
        attendees.append(name)
    
    name_count = sign_ins.count(name)
    if name_count > 1 and name not in repeaters:
        repeaters.append(name)

extra_sign_ins = len(sign_ins) - len(attendees)

print(f"Attendees: {attendees}")
print(f"Signed more than once: {repeaters}")
print(f"Extra sign-ins: {extra_sign_ins}")