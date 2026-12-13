from copy import deepcopy
from pprint import pprint


def run_robot_trial(map: list[list[str]]) -> int:
    """
    Example:
    #######
    #@#...#
    #.#.#.#
    #...#.#
    #.#####
    #....S#
    """
    to_explore = [(1, 1)]
    already_explored = {(1, 1): 0}
    shelter_coord = None
    while len(to_explore) > 0:
        i, j = to_explore.pop()
        current_count = already_explored[(i, j)]

        if map[i][j] == "S":
            shelter_coord = (i, j)
            break

        up_coord = (i - 1, j)
        up = map[up_coord[0]][up_coord[1]]
        if up_coord not in already_explored and up in ".S":
            already_explored[up_coord] = current_count + 1
            to_explore.append(up_coord)

        down_coord = (i + 1, j)
        down = map[down_coord[0]][down_coord[1]]
        if down_coord not in already_explored and down in ".S":
            already_explored[down_coord] = current_count + 1
            to_explore.append(down_coord)

        left_coord = (i, j - 1)
        left = map[left_coord[0]][left_coord[1]]
        if left_coord not in already_explored and left in ".S":
            already_explored[left_coord] = current_count + 1
            to_explore.append(left_coord)

        right_coord = (i, j + 1)
        right = map[right_coord[0]][right_coord[1]]
        if right_coord not in already_explored and right in ".S":
            # if less then add it, otherwise don't
            already_explored[right_coord] = current_count + 1
            to_explore.append(right_coord)

    return already_explored[shelter_coord]


def pretty_print(map: list[list[str]]):
    for row in map:
        for char in row:
            print(char, end="")
        print()


regions = []

with open("./10/input.txt", "r") as file:
    region_buffer = []
    line = file.readline()
    while line != "":
        if line == "\n":
            # done reading a region
            regions.append(deepcopy(region_buffer))
            region_buffer = []
        else:
            region_buffer.append(line.rstrip())  # add this line to the region
        line = file.readline()
    # done reading a region
    regions.append(deepcopy(region_buffer))
    region_buffer = []

# print out the regions - CORRECT
# pprint(regions)


# split each region into trials for earch robot
# add up each trial to get the region total
# at the end multiply each regions total together to get the final answer
region_counts = []
for region in regions:
    # identify wall segments
    flipped_region = list(zip(*region[::-1]))  # rotate region 90deg CW
    wall_indices = []
    for index, row in enumerate(flipped_region):
        is_wall = True
        for char in row:
            if char != "#":
                is_wall = False
                break
        if is_wall:
            wall_indices.append(index)

    # now create the trials
    region_instruction_count = 0
    for index in range(len(wall_indices) - 1):
        start = wall_indices[index]
        end = wall_indices[index + 1] + 1

        flipped_trial = flipped_region[start:end]
        trial = [list(x) for x in zip(*flipped_trial)][::-1]  # rotate 90deg CCW

        # run through this
        region_instruction_count += run_robot_trial(trial)

    # record this region count
    region_counts.append(region_instruction_count)


part_1_answer = 1
for count in region_counts:
    part_1_answer *= count
print("Part 1:", part_1_answer)
