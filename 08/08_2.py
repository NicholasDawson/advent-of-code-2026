# My Input
seed = "wsgmctdp"
start = 1568 + 100_000_000_000_000
length = 16

# seed = "abcde"
# start = 60 + 100_000_000_000_000
# length = 8

# First compute what the max step will be to get us to the desired start
max_step = 0
character_count = len(seed)
while character_count < (start + length):
    max_step += 1
    character_count += max_step

# we need to backtrack one step before we exceeded as our index to actually start at
character_count -= max_step

# now add to the seed until the length of the string equals 2x the max_step
step = 1
while len(seed) < (2 * max_step):
    to_add = seed[step - 1 : step - 1 + step][::-1]
    seed += to_add
    step += 1

# now we have the string to pull from to build out what the tail will look like
tail = seed[max_step - 1 : max_step - 1 + max_step][::-1]

# this tail will be inserted as the character_count index
index = start - character_count
password = tail[index - 1 : index - 1 + length]
print(f"Part 2, password={password}")
