from itertools import product

def append(screen: int, num: int) -> int:
    if screen == 0:
        return num
    return int(str(screen) + str(num))

def multiply(screen: int, num: int) -> int:
    if screen == 0:
        return 0
    return screen * num

def divide(screen: int, num: int) -> int:
    return screen // num # floor division

def replace(screen: int, old: int, new: int) -> int:
    return int(str(screen).replace(str(old), str(new)))

def octal(screen: int) -> int:
    return int(str(oct(screen))[2:]) # cut off the 0o prefix

def bksp(screen: int) -> int:
    screen_as_str = str(screen)
    if len(screen_as_str) == 1:
        return 0
    return int(str(screen)[:-1])

# input
# [9] [bksp] [*9] [/2] [*5] [oct] [1->9] [0->2] [3]
buttons = [
    (append, {'num': 9}),
    (bksp, {}),
    (multiply, {'num': 9}),
    (divide, {'num': 2}),
    (multiply, {'num': 5}),
    (octal, {}),
    (replace, {'old': 1, 'new': 9}),
    (replace, {'old': 0, 'new': 2}),
    (append, {'num': 3})
]

# test input
# buttons = [
#     (append, {'num': 9}),
#     (multiply, {'num': 9}),
#     (divide, {'num': 2}),
#     (replace, {'old': 1, 'new': 9}),
#     (octal, {}),
#     (bksp, {}),
# ]

screen_values = {0,} # start with 0 (no buttons pushed)

# up to 3 button presses
for size in range(1, 4):
    # go through all perms up to that size
    for p in product(buttons, repeat=size):
        screen = 0
        for btn in p:
            # call button function
            screen = btn[0](screen, **btn[1])
        screen_values.add(screen)

# sum up all numbers
print(sorted(screen_values))
print('Part 1:', sum(screen_values))
