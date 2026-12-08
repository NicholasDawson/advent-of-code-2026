# My Input
seed = "wsgmctdp"
start = 1568
length = 16

# Test Input
# seed = "abcde"
# start = 60
# length = 8

step = 1
while len(seed) < start + length:
    print(f"Step {step}:")
    print(seed)
    to_add = seed[step - 1 : step - 1 + step][::-1]
    seed += to_add
    step += 1
    print(seed)

password = seed[start - 1 : start - 1 + length]
print(f"Part 1, password={password}")
