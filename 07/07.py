from math import floor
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

        # X is between Y and Z
        case "between":
            # equations to solve for 1 given the other 2:
            # X = 0.5Y + 0.5Z
            # Y =   2X -    Z
            # Z =   2X -    Y

            # key = X
            key1 = segments[3]  # = Y
            key2 = segments[5]  # = Z

            # at least 2 keys must be solved already
            solved = {x for x in [key, key1, key2] if x in locations}
            if len(solved) < 2:
                return False

            # if we have two keys we can solve for the third
            if key1 in locations and key2 in locations:
                # We have Y and Z so...
                # X = 0.5Y + 0.5Z
                location1 = locations[key1]
                location2 = locations[key2]
                x = floor(location1[0] / 2 + location2[0] / 2)
                y = floor(location1[1] / 2 + location2[1] / 2)
                locations[key] = (x, y)
                return True
            elif key in locations and key2 in locations:
                # We have X and Z so...
                # Y =   2X -    Z
                location = locations[key]
                location2 = locations[key2]
                x = floor(2 * location[0] - location2[0])
                y = floor(2 * location[1] - location2[1])
                locations[key1] = (x, y)
                return True
            elif key in locations and key1 in locations:
                # We have X and Y so...
                # Z =   2X -    Y
                location = locations[key]
                location1 = locations[key1]
                x = floor(2 * location[0] - location1[0])
                y = floor(2 * location[1] - location1[1])
                locations[key2] = (x, y)
                return True
            else:
                return False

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
                    return False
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


while len(to_parse) > 528:
    # print(len(to_parse))
    clue = to_parse.pop()

    # if the clue couldn't be parsed yet
    if not parse_line(clue):
        # put it back to the bottom of the queue
        to_parse.insert(0, clue)

print("Part 1, shovel located at:", locations["SHOVEL"])


# Check to see if there are any shared deps or links between what's found so far and what is not
shared_links = set()
unsolved_locations = set()
unsolved_lines = []
for line in to_parse:
    deps = get_dependencies(line)
    deps_solved = []
    for dep in deps:
        if dep in locations:
            shared_links.add(dep)
            deps_solved.append(dep)
        else:
            unsolved_locations.add(dep)
    if deps_solved:
        print(f"{deps_solved}{(25 - len(deps_solved.__repr__())) * ' '}| {line}")
    else:
        unsolved_lines.append(line)
print(
    f"\n\n{len(unsolved_locations)} unsolved locations remaining:", unsolved_locations
)

print("=" * 25)
for line in unsolved_lines:
    print(line)
print("=" * 25)

print(f"\n\n{len(locations)} solved locations:", locations.keys())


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
