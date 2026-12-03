# Prototype for now atleast.

def show_instructions():
    go = "go [direction(example: north, south, east, west)]"
    get = "get [item]"
    print("Commands:")
    print(f"To move write '{go}'")
    print(f"To get an item write '{get}'")

def show_status():
    print("---------------------------")
    print(f"You are in the {currentroom}")
    if "item" in rooms[currentroom] and rooms[currentroom]["item"]:
        print(f"You see a {rooms[currentroom]['item']}")
    print("---------------------------")

rooms = {
        "bedroom": {
                    "south": "hall",
                    "item": "key"
        },
        "dining room": {
                    "west": "hall",
                    "item": "monster"
        },
        "garden": {
                    "west": "kitchen",
                    "item": "shovel"
                },
        "hall": {
                "south": "kitchen",
                "north": "bedroom",
                "east": "dining room"
                },
        "kitchen": {
                    "north": "hall",
                    "item": "potion",
                    "east": "garden"
                    }
        }

currentroom = "hall"
inventory = []

print("You are in the ", currentroom)



while True:
    show_instructions()
    show_status()
    move = input("Enter your move: ")
    move = move.split(" ", 1)
    if move[0] == "go":
        if move[1] in rooms[currentroom]:
            currentroom = rooms[currentroom][move[1]]
            print("You are now in the ", currentroom)
        else:
            print(f"You can't go {move[1]}.")

    
    if move[0] == "get":
        if move[1] == rooms[currentroom]["item"]:
            print(f"You have picked up a {move[1]}")
            inventory.append(move[1])
            rooms[currentroom]["item"] = ""
            print("Your inventory: ", inventory)
        else:
            print(f"You no longer see a {move[1]} in this room.")

    if "key" in inventory and currentroom == "garden":
        print("You have found the key and reached the garden. You win!")
        break
       