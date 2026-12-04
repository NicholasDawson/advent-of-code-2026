def solve(barcode: str) -> int:
    # get counts of each character
    character_counts = {}
    for char in barcode:
        if char not in character_counts:
            character_counts[char] = 0

        character_counts[char] += 1

    # if string has only one color type
    if len(character_counts) == 1:
        return 1

    # if string has a single color only + all question marks just use that color
    if len(character_counts) == 2 and "?" in character_counts:
        return 1

    # if string has all unique colors (no duplicates) and no ?
    if "?" not in character_counts and len(character_counts) == len(barcode):
        return len(barcode)

    # case of colors surrounded by ?
    stripped_barcode = barcode.strip("?")
    if (
        "?" in character_counts
        and len(barcode) - len(stripped_barcode) == character_counts["?"]
    ):
        return len(stripped_barcode)

    # case of unique colors surrounding a single ? (r?b)
    if (
        len(stripped_barcode) >= 3
        and len(stripped_barcode) % 2 == 1
        and len(character_counts) == 3
    ):
        return 3

    # case of unique colors surrounding a even number of ? (r??b) => rbrb which is repeatable
    if (
        len(stripped_barcode) >= 4
        and len(stripped_barcode) % 2 == 0
        and len(character_counts) == 3
    ):
        return 2

    # then we actually have to figure the rest out...
    raise ValueError(
        f"No condition for this type of barcode: {barcode}",
    )


# read each instruction and call the solver function on it
instruction_count = 0
missing_cases = 0

with open("./04/input.txt", "r") as file:
    line = file.readline().rstrip()
    while line != "":
        try:
            instruction_count += solve(line)
        except ValueError as error:
            missing_cases += 1
            print(error)

        line = file.readline().rstrip()

print("Part 1:", instruction_count)
print("Missing Cases:", missing_cases)
