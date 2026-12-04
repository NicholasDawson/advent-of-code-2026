VISUALIZE_SQUARES = False

forest = []

# read input into the forest as grid of booleans
with open("./03/input.txt", "r") as file:
    line = file.readline().rstrip()
    while line != "":
        forest.append([x == "#" for x in line])

        # read new line at the end
        line = file.readline().rstrip()

# grab forest size
forest_size = len(forest)


# define search for squares function
def find_squares(i: int, j: int) -> int:
    # drop out early if no tree even present
    if not forest[i][j]:
        return 0

    max_size = forest_size - max(i, j)

    # don't check if we are on an edge
    if max_size == 1:
        return 0

    # iterate through all square sizes to check
    # x = how far to look out from each corner to check
    squares_count = 0
    for x in range(1, max_size):
        # it's assumed that top_left is true
        top_right = forest[i + x][j]
        bottom_left = forest[i][j + x]
        bottom_right = forest[i + x][j + x]

        if top_right and bottom_left and bottom_right:
            squares_count += 1

    return squares_count


def find_squares_rotated(i: int, j: int) -> int:
    # drop out early if no tree even present
    if not forest[i][j]:
        return 0

    # iterate through all square sizes to check
    # just check all sizes no matter what because rotated could fit weird (no guarentees like before)
    squares_count = 0
    for size in range(1, forest_size):
        # iterate through all possible angles
        for angle in range(size):
            # try to catch index errors
            try:
                # it's assumed that top_left is true
                tr = (
                    i + angle,
                    j + size - angle,
                )  # top right indices (i, j) shifted by angle
                br = (
                    i + size,
                    j + size - angle - angle,
                )  # bottom right indices (i, j) shifted by angle
                bl = (
                    i + size - angle,
                    j - angle,
                )  # bottom left indices (i, j) shifted by angle

                # check for negative indeces that are invalid
                if min(tr + br + bl) < 0:
                    continue

                # now check if trees at all locations in the forest
                if (
                    forest[tr[0]][tr[1]]
                    and forest[br[0]][br[1]]
                    and forest[bl[0]][bl[1]]
                ):
                    squares_count += 1

                    # debug visu
                    if VISUALIZE_SQUARES:
                        for x in range(forest_size):
                            for y in range(forest_size):
                                if x == i and y == j:
                                    print("1", end="")
                                elif x == i + angle and y == j + size - angle:
                                    print("2", end="")
                                elif x == i + size and y == j + size - angle - angle:
                                    print("3", end="")
                                elif x == i + size - angle and y == j - angle:
                                    print("4", end="")
                                else:
                                    print(".", end="")
                            print()
                        print("=========================================")
                    # end debug visu

            # catch index errors and do nothing (easiest way to handle)
            except IndexError:
                pass

    return squares_count


# basically for each tree check all possible squares where it is the top left
total_squares = 0
for i in range(forest_size):
    for j in range(forest_size):
        total_squares += find_squares(i, j)

print("Part 1:", total_squares)

# basically for each tree check all possible squares where it is the top left
# includes rotations up to, but not equal to 180deg clockwise
total_squares_rotated = 0
for i in range(forest_size):
    for j in range(forest_size):
        total_squares_rotated += find_squares_rotated(i, j)

print("Part 2:", total_squares_rotated)
