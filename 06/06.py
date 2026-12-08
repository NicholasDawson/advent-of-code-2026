from math import sqrt

# trying a hashmap where key = light_id, and value = all connected lights
wiring_map: dict[int, set[int]] = {}


def add_to_wiring_map(id: int, connections: list[int]):
    # make sure the id is in the map
    if id not in wiring_map:
        wiring_map[id] = set()

    # now add all connections as being connected to id
    for c in connections:
        wiring_map[id].add(c)

        # now make sure each connection is connected to the id
        if c not in wiring_map:
            wiring_map[c] = set()
        wiring_map[c].add(id)


# read each line and parse connections to build an undirected graph
with open("./06/input.txt", "r") as file:
    line = file.readline().rstrip()
    while line != "":
        # parse line into light ID and what its connected to
        light_id, connections = line.split("-")
        light_id = int(light_id)
        connections = [int(x) for x in connections.split(",")]

        add_to_wiring_map(light_id, connections)

        line = file.readline().rstrip()


# built the grid
# it's a large square grid, so I know the size based on the amount of IDs
grid_size = int(sqrt(len(wiring_map)))
grid = []
placed = set()
for _ in range(grid_size):
    grid.append([None] * grid_size)

# i need to start my solution with a corner piece because I know they
# are the only ones that have 2 connectsion
starting_id = next(id for id in wiring_map if len(wiring_map[id]) == 2)


def print_grid():
    # print out the grid
    for row_index, row in enumerate(grid):
        for index, c in enumerate(row):
            if c is None:
                print("[  ]", end="")
            else:
                print(f"{c:04d}", end="")
            if index < grid_size - 1:
                print("--", end="")
        print()
        if row_index < grid_size - 1:
            print(" |    " * (grid_size))


def print_grid_progress():
    lights_placed = 0
    for row in grid:
        for c in row:
            if c is not None:
                lights_placed += 1
    print(f"{lights_placed} / {grid_size**2}")


def check_grid() -> bool:
    for x, row in enumerate(grid):
        for y, id in enumerate(row):
            if id is None:
                continue

            surrounding_ids = set()
            # 1) right
            if y < grid_size - 1:
                surrounding_ids.add(grid[x][y + 1])
            # 2) bottom
            if x < grid_size - 1:
                surrounding_ids.add(grid[x + 1][y])
            # 3) left
            if y > 0:
                surrounding_ids.add(grid[x][y - 1])
            # 4) top
            if x > 0:
                surrounding_ids.add(grid[x - 1][y])

            surrounding_ids.discard(None)

            if not surrounding_ids.issubset(wiring_map[id]):
                return False
    return True


# algo:
# 1) pick a corner, start trying to traverse right and basically do a spiral

current_id = starting_id
current_index = (0, 0)
direction = 1
while len(placed) < len(wiring_map):
    # place this id at this grid_index
    grid[current_index[0]][current_index[1]] = current_id
    placed.add(current_id)

    print(f"PLACING {current_id} at {current_index} | direction = {direction}")
    print_grid()
    print("=====================================")
    if not check_grid():
        raise ValueError("📛GRID BAD")

    if len(placed) == len(wiring_map):
        # completed making the grid
        print_grid()
        middle_id = grid[grid_size // 2][grid_size // 2]
        print("Part 1:", middle_id)
        print("Part 1:", current_id)
        break

    # figure out what the next_index should be to target
    next_index = None

    # 1) right
    if direction == 1:
        next_index = (current_index[0], current_index[1] + 1)
    # 2) bottom
    elif direction == 2:
        next_index = (current_index[0] + 1, current_index[1])
    # 3) left
    elif direction == 3:
        next_index = (current_index[0], current_index[1] - 1)
    # 4) top
    elif direction == 4:
        next_index = (current_index[0] - 1, current_index[1])

    print("Next Index =", next_index)

    # check if we hit a wall
    if (
        next_index[0] >= grid_size
        or next_index[1] >= grid_size
        or next_index[0] < 0
        or next_index[1] < 0
        or grid[next_index[0]][next_index[1]] is not None
    ):
        print("HIT A WALL - SWITCHING DIRECTIONS")
        direction += 1
        if direction > 4:
            direction = 1

        # assign new index if we hit a wall
        # 1) right
        if direction == 1:
            next_index = (current_index[0], current_index[1] + 1)
        # 2) bottom
        elif direction == 2:
            next_index = (current_index[0] + 1, current_index[1])
        # 3) left
        elif direction == 3:
            next_index = (current_index[0], current_index[1] - 1)
        # 4) top
        elif direction == 4:
            next_index = (current_index[0] - 1, current_index[1])

        print("NEW Next Index =", next_index)

    # at the next index, check its surrounding ids
    surrounding_indices = []
    # 1) right
    if next_index[1] < grid_size - 1:
        surrounding_indices.append((next_index[0], next_index[1] + 1))
    # 2) bottom
    if next_index[0] < grid_size - 1:
        surrounding_indices.append((next_index[0] + 1, next_index[1]))
    # 3) left
    if next_index[1] > 0:
        surrounding_indices.append((next_index[0], next_index[1] - 1))
    # 4) top
    if next_index[0] > 0:
        surrounding_indices.append((next_index[0] - 1, next_index[1]))

    # find ids connected to the next index
    surrounding_ids = [
        grid[i[0]][i[1]] for i in surrounding_indices if grid[i[0]][i[1]] is not None
    ]

    next_id = None

    # if there are more than 1 surrounding id, (because 1 is just the existing id we are branching from)
    # then we know the next_id should be the intersection of all the surrounding ids connections
    if len(surrounding_ids) > 1:
        print("More than 1 surrounding ID", len(surrounding_ids))
        connections = wiring_map[surrounding_ids[0]]
        for id in surrounding_ids[1:]:
            # intersect with the first and surrounding ids
            connections = connections.intersection(wiring_map[id])

        # now from the intersections, remove the ids that have already been placed
        connections = connections.difference(placed)

        # now we should be left with one connection
        if len(connections) != 1:
            raise ValueError("Should only be 1 connection here, saw", len(connections))

        next_id = connections.pop()

    # if there are only 1 surrounding ID then we just have to pick by using the number of connections
    else:
        print("only 1 surrounding ID...")
        # now determine what ID should go there
        next_id_connections = 999
        print(f"currently looking for connections from {current_id}")
        print("possible connections:", wiring_map[current_id].difference(placed))
        for connection in wiring_map[current_id].difference(placed):
            # the id needs to have 2 or less connections to be valid
            # if there are multiple with 2, pick one it doesn't matter
            valid_connections = wiring_map[connection].difference({current_id})
            print(f"considering {connection}")
            print(
                f"\t {len(valid_connections)} connections from here:", valid_connections
            )
            if len(valid_connections) < next_id_connections:
                print("next least, so making it the next_id")
                next_id_connections = len(valid_connections)
                next_id = connection

        print(f"next_id = {next_id} | count = {next_id_connections}")

    current_id = next_id
    current_index = next_index
