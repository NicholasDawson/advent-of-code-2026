sort_keys = {
    "r": 0,
    "o": 5,
    "y": 4,
    "g": 3,
    "b": 2,
    "v": 1,
}

current_waypoint = "r"
total_distance = 0

# Read the input character by character
with open("./02/input.txt", "r") as file:
    program = list(file.readline().rstrip())  # read full sequence as list

    sorted_program = sorted(program, key=sort_keys.__getitem__)

    print("".join(sorted_program))
