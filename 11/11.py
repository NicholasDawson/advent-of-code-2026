acc = 2026


def execute_instruction(line: str):
    global acc
    segs = line.split(" ")

    # check an if statement first
    if len(segs) > 5 and (
        (segs[7] == ">" and acc <= int(segs[8]))
        or (segs[7] == "<" and acc >= int(segs[8]))
    ):
        return

    # add or subtract
    if segs[3] == "+":
        acc += int(segs[4])
    elif segs[3] == "-":
        acc = int(segs[2]) - acc


with open("./11/input.txt", "r") as file:
    line = file.readline().rstrip()

    while line != "":
        execute_instruction(line)

        line = file.readline().rstrip()

print("Part 1:", acc)
