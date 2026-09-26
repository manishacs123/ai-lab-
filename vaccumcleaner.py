# Vacuum Cleaner Problem

room_a = input("Enter status of Room A (Clean/Dirty): ").capitalize()
room_b = input("Enter status of Room B (Clean/Dirty): ").capitalize()

location = input("Enter vacuum location (A/B): ").upper()

print("\nStarting Vacuum Cleaner...\n")

if location == "A":
    if room_a == "Dirty":
        print("Room A is Dirty")
        print("Action: Suck")
        room_a = "Clean"

    print("Move: Right")
    location = "B"

    if room_b == "Dirty":
        print("Room B is Dirty")
        print("Action: Suck")
        room_b = "Clean"

else:
    if room_b == "Dirty":
        print("Room B is Dirty")
        print("Action: Suck")
        room_b = "Clean"

    print("Move: Left")
    location = "A"

    if room_a == "Dirty":
        print("Room A is Dirty")
        print("Action: Suck")
        room_a = "Clean"

print("\nFinal Status:")
print("Room A:", room_a)
print("Room B:", room_b)
print("Vacuum Location:", location)
