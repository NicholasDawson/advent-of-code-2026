from pprint import pprint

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


# basically for each tree check all possible squares where it is the top left
total_squares = 0
for i in range(forest_size):
    for j in range(forest_size):
        total_squares += find_squares(i, j)

print("Part 1:", total_squares)
