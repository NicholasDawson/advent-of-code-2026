locations: dict[str, tuple[int, int]] = {}  # example "A" -> (10606, 13707)


def parse_line(raw_line: str) -> bool:
    segments = raw_line.split(" ")
    key = segments[0]

    third_seg = segments[2]
    match third_seg:
        # X is at 123,456
        case "at":
            coords = [int(x) for x in segments[3].split(",")]
            locations[key] = (coords[0], coords[1])
            return True

        # Z is between X and Y
        case "between":
            key1 = segments[3]
            key2 = segments[5]
            if key1 not in locations or key2 not in locations:
                return False
            else:
                location1 = locations[key1]
                location2 = locations[key2]
                x = location1[0] - ((location1[0] - location2[0]) // 2)
                y = location1[1] - ((location1[1] - location2[1]) // 2)
                locations[key] = (x, y)
                return True

        # Y is -2,+8 from X
        case _:
            # edge case where offset = (0, 0)
            offset = [int(x) for x in segments[2].split(",")]
            if offset[0] == 0 and offset[1] == 0:
                locations[key] = (offset[0], offset[1])
                return True

            key1 = segments[4]
            if key1 not in locations:
                return False
            else:
                offset = [int(x) for x in segments[2].split(",")]
                location1 = locations[key1]
                x = location1[0] + offset[0]
                y = location1[1] + offset[1]
                locations[key] = (x, y)
                return True


def get_dependencies(raw_line: str) -> list[str]:
    print(raw_line)
    segments = raw_line.split(" ")

    third_seg = segments[2]
    match third_seg:
        # X is at 123,456
        case "at":
            return []

        # Z is between X and Y
        case "between":
            key1 = segments[3]
            key2 = segments[5]
            return [key1, key2]

        # Y is -2,+8 from X
        case _:
            key1 = segments[4]
            return [key1]


# read each location line by line
to_parse = []
clues_by_key = {}
with open("./07/input.txt", "r") as file:
    raw_line = file.readline().rstrip()

    while raw_line != "":
        to_parse.insert(0, raw_line)

        segments = raw_line.split(" ")
        clues_by_key[segments[0]] = " ".join(segments[1:])

        raw_line = file.readline().rstrip()


while len(to_parse) > 0 and "SHOVEL" not in locations:
    clue = to_parse.pop()

    # if the clue couldn't be parsed yet
    if not parse_line(clue):
        # put it back to the bottom of the queue
        to_parse.insert(0, clue)

print("Part 1, shovel located at:", locations["SHOVEL"])

# ======================================================
# Now that we've located the shovel, we hit a dead end in terms of obvious clues
# we likeley need to get more clever to determine this using like a system of equations

# I want to first visualize the chain of dependencies starting at X working my way down
unsolved_lines = {}
for line in to_parse:
    key = line.split(" ")[0]
    unsolved_lines[key] = line

deps = get_dependencies(unsolved_lines["X"])
while len(deps) > 0:
    next_dep = deps.pop()
    if next_dep not in unsolved_lines:
        print(f"❌{next_dep}")
        continue
    for d in get_dependencies(unsolved_lines[next_dep]):
        deps.insert(0, d)
