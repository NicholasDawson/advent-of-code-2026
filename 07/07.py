from sys import exit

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

            key1 = segments[4]  # X in the example (key is Y)
            if key1 not in locations:
                # if X is not defined, try flipping the statement around in case Y is already
                if key in locations:
                    location = locations[key]
                    x = location[0] - offset[0]  # negate the offset
                    y = location[1] - offset[1]  # negate the offset
                    locations[key1] = (x, y)
                    return True
            else:
                location1 = locations[key1]
                x = location1[0] + offset[0]
                y = location1[1] + offset[1]
                locations[key] = (x, y)
                return True


def get_dependencies(raw_line: str) -> list[str]:
    segments = raw_line.split(" ")
    key = segments[0]

    third_seg = segments[2]
    match third_seg:
        # X is at 123,456
        case "at":
            return [key]

        # Z is between X and Y
        case "between":
            key1 = segments[3]
            key2 = segments[5]
            return [key, key1, key2]

        # Y is -2,+8 from X
        case _:
            key1 = segments[4]
            return [key, key1]


# read each location line by line
to_parse = []
all_lines = []
with open("./07/input.txt", "r") as file:
    raw_line = file.readline().rstrip()

    while raw_line != "":
        to_parse.insert(0, raw_line)
        all_lines.insert(0, raw_line)

        raw_line = file.readline().rstrip()


while len(to_parse) > 0 and "SHOVEL" not in locations:
    clue = to_parse.pop()

    # if the clue couldn't be parsed yet
    if not parse_line(clue):
        # put it back to the bottom of the queue
        to_parse.insert(0, clue)

print("Part 1, shovel located at:", locations["SHOVEL"])


# Check to see if there are any shared deps or links between what's found so far and what is not
shared_links = set()
for line in to_parse:
    deps = get_dependencies(line)
    deps_solved = []
    for dep in deps:
        if dep in locations:
            shared_links.add(dep)
            deps_solved.append(dep)
    if deps_solved:
        print(f"{deps_solved}{(25 - len(deps_solved.__repr__())) * ' '}| {line}")
print("Shared Links:", shared_links)

exit()

# ======================================================
# Now that we've located the shovel, we hit a dead end in terms of obvious clues
# we likeley need to get more clever to determine this using like a system of equations

# it seems like there are locations that have equivilent clues
# maybe if I follow the chain I can solve it...
#
# similarities to jump I've found:
# 1) two keys share the same clue
# 2) one key has two clues

clues_by_key = {}
keys_by_clue = {}
for line in all_lines:
    segments = line.split(" ")
    key = segments[0]
    clue = " ".join(segments[1:])
    clues_by_key[key] = clue
    if clue not in keys_by_clue:
        keys_by_clue[clue] = set()
    keys_by_clue[clue].add(key)

clue_chain = []
current_location = "X"
while current_location not in locations:
    # get the clue of the current location
    clue = clues_by_key[current_location]

    # find what key matches that clue
    matching_keys = keys_by_clue[clue].difference(current_location)

    if len(matching_keys) != 1:
        raise ValueError("clue should only match 1 other!")

    key = matching_keys.pop()  # key that matches clue with current_location

    # now we need to look at
