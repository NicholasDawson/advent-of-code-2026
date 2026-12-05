MAX_SCREEN = 9999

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

screen_values = set() # start with 0 (no buttons pushed)

screens_to_check = [0]
while len(screens_to_check) > 0:
    screen = screens_to_check.pop()
    screen_values.add(screen)

    for op in range(len(buttons)):
        new_screen = buttons[op][0](screen, **buttons[op][1])
        # if we hit a deadend, continue to next operator
        if new_screen == screen or new_screen > MAX_SCREEN or new_screen in screen_values:
            continue
        # otherwise, continue trying all operators on the next screen
        else:
            screens_to_check.append(new_screen)

# sum up all numbers
print('Part 2:', sum(screen_values))
