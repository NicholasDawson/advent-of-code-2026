waypoints = list("roygbvroygbv")

lookup_starting_index = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

current_waypoint = "r"
total_distance = 0

# Read the input character by character
with open("./02/sorted_program.txt", "r") as file:
    target = file.read(1)  # read 1 character
    while target != "\n":
        start_index = lookup_starting_index[current_waypoint]
        end_index = start_index + 1

        while waypoints[end_index] != target:
            end_index += 1

        total_distance += end_index - start_index

        current_waypoint = target
        target = file.read(1)


print("Part 1:", total_distance)
