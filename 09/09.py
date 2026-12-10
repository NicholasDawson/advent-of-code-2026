# build the board and surround it with obstacles
# to make later computations easier
from enum import Enum

board = []

FILENAME = "input"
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


class TraceProp(Enum):
    UNKNOWN = 0
    TRACE_UP = 1
    TRACE_RIGHT = 2
    TRACE_DOWN = 3
    TRACE_LEFT = 4
    WALL_UP = 5
    WALL_RIGHT = 6
    WALL_DOWN = 7
    WALL_LEFT = 8


PLACEABLE_CHARS = {"-", "|", "F", "7", "L", "J"}

CHAR_PROPS = {
    "#": {
        TraceProp.WALL_UP,
        TraceProp.WALL_DOWN,
        TraceProp.WALL_LEFT,
        TraceProp.WALL_RIGHT,
    },
    ".": {TraceProp.UNKNOWN},
    "-": {
        TraceProp.WALL_UP,
        TraceProp.WALL_DOWN,
        TraceProp.TRACE_LEFT,
        TraceProp.TRACE_RIGHT,
    },
    "|": {
        TraceProp.TRACE_UP,
        TraceProp.TRACE_DOWN,
        TraceProp.WALL_LEFT,
        TraceProp.WALL_RIGHT,
    },
    "F": {
        TraceProp.WALL_UP,
        TraceProp.TRACE_RIGHT,
        TraceProp.TRACE_DOWN,
        TraceProp.WALL_LEFT,
    },
    "7": {
        TraceProp.WALL_UP,
        TraceProp.TRACE_LEFT,
        TraceProp.TRACE_DOWN,
        TraceProp.WALL_RIGHT,
    },
    "L": {
        TraceProp.WALL_DOWN,
        TraceProp.TRACE_RIGHT,
        TraceProp.TRACE_UP,
        TraceProp.WALL_LEFT,
    },
    "J": {
        TraceProp.WALL_DOWN,
        TraceProp.TRACE_UP,
        TraceProp.TRACE_LEFT,
        TraceProp.WALL_RIGHT,
    },
}


past_change_count = 9999
current_change_count = 0

while past_change_count > 0 or current_change_count > 0:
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

            required_props = set()

            # fmt: off
            # UP
            if TraceProp.UNKNOWN in CHAR_PROPS[up] or TraceProp.WALL_DOWN in CHAR_PROPS[up]:
                required_props.add(TraceProp.WALL_UP)
            if TraceProp.UNKNOWN in CHAR_PROPS[up] or TraceProp.TRACE_DOWN in CHAR_PROPS[up]:
                required_props.add(TraceProp.TRACE_UP)

            # DOWN
            if TraceProp.UNKNOWN in CHAR_PROPS[down] or TraceProp.WALL_UP in CHAR_PROPS[down]:
                required_props.add(TraceProp.WALL_DOWN)
            if TraceProp.UNKNOWN in CHAR_PROPS[down] or TraceProp.TRACE_UP in CHAR_PROPS[down]:
                required_props.add(TraceProp.TRACE_DOWN)

            # LEFT
            if TraceProp.UNKNOWN in CHAR_PROPS[left] or TraceProp.WALL_RIGHT in CHAR_PROPS[left]:
                required_props.add(TraceProp.WALL_LEFT)
            if TraceProp.UNKNOWN in CHAR_PROPS[left] or TraceProp.TRACE_RIGHT in CHAR_PROPS[left]:
                required_props.add(TraceProp.TRACE_LEFT)

            # RIGHT
            if TraceProp.UNKNOWN in CHAR_PROPS[right] or TraceProp.WALL_LEFT in CHAR_PROPS[right]:
                required_props.add(TraceProp.WALL_RIGHT)
            if TraceProp.UNKNOWN in CHAR_PROPS[right] or TraceProp.TRACE_LEFT in CHAR_PROPS[right]:
                required_props.add(TraceProp.TRACE_RIGHT)
            # fmt: on

            # now we have identified what critera our character must have
            # lets find what characters could be placed
            candidates = []
            for char in PLACEABLE_CHARS:
                if CHAR_PROPS[char].issubset(required_props):
                    candidates.append(char)

            # if only one character matches the criteria we can place it
            if len(candidates) == 1:
                board[i][j] = candidates[0]
                current_change_count += 1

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
# print_board()
