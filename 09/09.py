# build the board and surround it with obstacles
# to make later computations easier
board = []

FILENAME = "testinput3"
with open(f"./09/{FILENAME}.txt", "r") as file:
    line = file.readline().rstrip()
    while line != "":
        board.append(["#"] + list(line) + ["#"])
        line = file.readline().rstrip()

    board.insert(0, ["#"] * len(board[0]))
    board.append(["#"] * len(board[0]))

import hashlib


def hash_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()[:8]


def write_board_for_diff(time: int):
    program_hash = hash_file("./09/09.py")
    with open(f"./09/solution-{FILENAME}-{program_hash}.txt", "w") as file:
        file.write(str(time) + "\n")
        for row in board[1:-1]:
            pretty_row = "".join([x for x in row[1:-1]])
            file.write(pretty_row + "\n")


def print_board():
    for row in board[1:-1]:
        for char in row[1:-1]:
            print(char, end="")
        print()


def write_pretty_board():
    # ┌─┐
    # │ │
    # └─┘
    PRETTY_CHARS = {
        "|": "│",
        "-": "─",
        "F": "┌",
        "7": "┐",
        "L": "└",
        "J": "┘",
        ".": ".",
        "#": "█",
    }
    program_hash = hash_file("./09/09.py")
    with open(f"./09/{FILENAME}-visu-{program_hash}.txt", "w") as file:
        for row in board:
            pretty_row = "".join([PRETTY_CHARS[x] for x in row])
            file.write(pretty_row + "\n")


past_change_count = 9999
current_change_count = 0
while past_change_count != current_change_count:
    past_change_count = current_change_count
    current_change_count = 0
    # fill in traces at each corner
    for i in range(1, len(board) - 1):
        for j in range(1, len(board) - 1):
            if board[i][j] != ".":
                continue

            up = board[i - 1][j]
            down = board[i + 1][j]
            left = board[i][j - 1]
            right = board[i][j + 1]

            # wedge into a corner
            if up in "#LJ-" and left in "#7J|":
                board[i][j] = "F"
                current_change_count += 1
            elif up in "#LJ-" and right in "#FL|":
                board[i][j] = "7"
                current_change_count += 1
            elif down in "#F7-" and left in "#7J|":
                board[i][j] = "L"
                current_change_count += 1
            elif down in "#F7-" and right in "#FL|":
                board[i][j] = "J"
                current_change_count += 1

            # connect open angles
            elif up in "F7|" and right in "7J-":
                board[i][j] = "L"
                current_change_count += 1
            elif up in "F7|" and left in "FL-":
                board[i][j] = "J"
                current_change_count += 1
            elif down in "LJ|" and right in "7J-":
                board[i][j] = "F"
                current_change_count += 1
            elif down in "LJ|" and left in "FL-":
                board[i][j] = "7"
                current_change_count += 1

    # print_board()

    # now try to fill in horizontal or vertical traces that are obvious
    for i in range(1, len(board) - 1):
        for j in range(1, len(board) - 1):
            down = board[i + 1][j]
            right = board[i][j + 1]

            # check right to left
            if board[i][j] in "FL-" and right == ".":
                try:
                    right2 = board[i][j + 2]
                    if right2 in "7J-":
                        board[i][j + 1] = "-"
                        current_change_count += 1
                except IndexError:
                    pass

            # check up to down
            if board[i][j] in "F7|" and down == ".":
                try:
                    down2 = board[i + 2][j]
                    if down2 in "LJ|":
                        board[i + 1][j] = "|"
                        current_change_count += 1
                except IndexError:
                    pass


# We have the board built, now I try to calculate the print time
BASE_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def calculate_position_factor(i: int, j: int, char: str) -> int:
    if char not in BASE_TIME:
        return 0

    # add 1 for each tile between this one and the top edge
    top_adder = i * 1
    # add 1000 for each tile between this one and the left edge
    left_adder = j * 1000

    return BASE_TIME[char] * (1 + top_adder + left_adder)


total_time = 0
for i in range(1, len(board) - 1):
    for j in range(1, len(board) - 1):
        i_actual = i - 1
        j_actual = j - 1
        char_actual = board[i][j]
        total_time += calculate_position_factor(i_actual, j_actual, char_actual)

print(total_time)
write_pretty_board()
write_board_for_diff(total_time)
print_board()
