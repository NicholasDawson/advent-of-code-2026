# trying a hashmap where key = light_id, and value = all connected lights
from math import sqrt

DEBUG = True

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


# algo:
# 1) pick an ID to start with, and assign
# where one connection could go (start up for example)
# 2) then recurse on that id to assign it's connections
# 3) if I hit a point where adding a connection is invalid then I return
# False and bubble up where the original one tries in a new position


def add_to_grid(id: int, grid_index: tuple[int, int]) -> bool:
    def failed_to_add():
        grid[grid_index[0]][grid_index[1]] = None
        placed.remove(id)

    # if this id already placed, just bail out right away
    if id in placed:
        return True

    # place this id at this grid_index
    grid[grid_index[0]][grid_index[1]] = id
    placed.add(id)

    # debug print
    print_grid_progress()
    if DEBUG:
        print(f"ADD_TO_GRID(id={id}, grid_index={grid_index})")
        print_grid()
        print("=" * 45)

    # figure out what are the surrounding indices
    surrounding_indices = []
    # 1) right
    if grid_index[1] < grid_size - 1:
        surrounding_indices.append((grid_index[0], grid_index[1] + 1))
    # 2) bottom
    if grid_index[0] < grid_size - 1:
        surrounding_indices.append((grid_index[0] + 1, grid_index[1]))
    # 3) left
    if grid_index[1] > 0:
        surrounding_indices.append((grid_index[0], grid_index[1] - 1))
    # 4) top
    if grid_index[0] > 0:
        surrounding_indices.append((grid_index[0] - 1, grid_index[1]))

    # validate existing connections, any existing must be connected to this id
    valid = True
    open_spots = []
    ids_already_connected = set()
    for index in surrounding_indices:
        if grid[index[0]][index[1]] is not None:
            if grid[index[0]][index[1]] not in wiring_map[id]:
                if DEBUG:
                    print(
                        f"ℹ️ Connection invalid: {grid[index[0]][index[1]]} not in {wiring_map[id]} for id={id}"
                    )
                valid = False
                break
            else:
                ids_already_connected.add(grid[index[0]][index[1]])
        else:
            open_spots.append(index)

    # if any of the connections already there aren't valid, then remove this
    # id from the grid and backtrack up
    if not valid:
        if DEBUG:
            print(f"ℹ️ Failed to add {id} because some existing connections arent valid")
        failed_to_add()
        return False

    # also check if the number of open spots matches the nunmber of connections that
    ids_to_connect = wiring_map[id].difference(ids_already_connected)
    if len(ids_to_connect) != len(open_spots):
        if DEBUG:
            print(
                f"ℹ️ Failed to add {id} because open spots and ids to connect are not equal ids={len(ids_to_connect)} vs spots={len(open_spots)}"
            )
        failed_to_add()
        return False

    # if there is nothing left to connect, just bail out early
    if len(ids_to_connect) == 0:
        if DEBUG:
            print(f"ℹ️ Added {id} successfully, nothing left to connect.")
        return True

    while len(ids_to_connect) > 0:
        # try to add the next connection
        new_id = ids_to_connect.pop()
        added = False
        for index in open_spots:
            # try to add to the grid
            # if successful move onto placing the next id
            if add_to_grid(new_id, index):
                if DEBUG:
                    print(f"✅ Added {new_id} to {index}")
                open_spots.remove(index)
                added = True
                break
            # if not successful
            else:
                if DEBUG:
                    print(f"❌ Failed to add {new_id} to {index}")
                # try to place in the next index
                continue
        if not added:
            if DEBUG:
                print(f"📛 Could not find a spot to place {new_id}")
            failed_to_add()
            return False

    if DEBUG:
        print(f"ℹ️ Reached the end for {id}")
    return True


# start with a corner at 0,0 (top left)
add_to_grid(starting_id, (0, 0))

# print_grid()
