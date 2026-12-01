# Read the input line by line
count_by_id = {}
with open("./01/input.txt", "r") as file:
    line = file.readline().rstrip()
    while line != "":
        id_as_int = int(line)  # parse line as integer

        # add id to dict if not there
        if id_as_int not in count_by_id:
            count_by_id[id_as_int] = 0

        # increment count of that ID by 1
        count_by_id[id_as_int] += 1

        # read new line at the end
        line = file.readline().rstrip()

# Now sort the IDs by count to find the top 3
# - this uses dict keys as the data to be sorted
# - the count is used as the sort key
# - reverse = True sorts in descending order instead of the default ascending
ids_sorted_by_count = sorted(count_by_id, key=count_by_id.__getitem__, reverse=True)

# Finally, multiply the top 3 IDs together to produce the answer
answer = ids_sorted_by_count[0] * ids_sorted_by_count[1] * ids_sorted_by_count[2]
print("Part 1:", answer)

# =====================================
# PART 2

# Multiply the bottom 3 IDs together to produce the answer
answer2 = ids_sorted_by_count[-1] * ids_sorted_by_count[-2] * ids_sorted_by_count[-3]
print("Part 2:", answer2)
