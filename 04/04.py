def solve(barcode: str) -> int:
    # modulo approach
    for instruction_count in range(1, len(barcode)):
        valid = True
        character_indices = {}
        for index, char in enumerate(barcode):
            # skip question marks
            if char == '?':
                continue

            # otherwise find what repeating index a character has
            mod_index = index % instruction_count

            # set that mod_index to be this character
            if mod_index not in character_indices:
                character_indices[mod_index] = char

            # if a different character is already in that mod index - this is invalid (break)
            elif mod_index in character_indices and character_indices[mod_index] != char:
                valid = False
                break

        if valid:
            return instruction_count

    # if no repeating pattern works, just return the length of the whole barcode
    return len(barcode)

# read each instruction and call the solver function on it
instruction_count = 0

with open("./04/input.txt", "r") as file:
    line = file.readline().rstrip()
    while line != "":
        instruction_count += solve(line)

        line = file.readline().rstrip()

print("Part 1:", instruction_count)

# =========================================

with open("./04/input.txt", "r") as file:
    big_barcode = ''
    line = file.readline().rstrip()
    while line != "":
        big_barcode += line
        line = file.readline().rstrip()

print("Part 2:", solve(big_barcode))
