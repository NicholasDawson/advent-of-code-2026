# trying a hashmap where key = light_id, and value = all connected lights
from math import sqrt
from pprint import pprint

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
with open('./06/input.txt', 'r') as file:
    line = file.readline().rstrip()
    while line != '':
        # parse line into light ID and what its connected to
        light_id, connections = line.split('-')
        light_id = int(light_id)
        connections = [int(x) for x in connections.split(',')]

        add_to_wiring_map(light_id, connections)

        line = file.readline().rstrip()


# built the grid
# it's a large square grid, so I know the size based on the amount of IDs
grid_size = int(sqrt(len(wiring_map)))
grid = []
for _ in range(grid_size):
    grid.append([None] * grid_size)

# i need to start my solution with a corner piece because I know they
# are the only ones that have 2 connectsion
starting_id = next(id for id in wiring_map if len(wiring_map[id]) == 2)

def print_grid():
    # print out the grid
    for row in grid:
        for c in row:
            if c is None:
                print('_', end='')
            else:
                print('#', end='')
        print()

def print_grid_progress():
    lights_placed = 0
    for row in grid:
        for c in row:
            if c is not None:
                lights_placed += 1
    print(f'{lights_placed}\t / \t {grid_size**2}')

# algo:
# 1) pick an ID to start with, and assign
# where one connection could go (start up for example)
# 2) then recurse on that id to assign it's connections
# 3) if I hit a point where adding a connection is invalid then I return
# False and bubble up where the original one tries in a new position

def add_to_grid(id: int, grid_index: tuple[int, int]) -> bool:
    # place this id at this grid_index
    grid[grid_index[0]][grid_index[1]] = id

    # figure out what are the surrounding indices
    surrounding_indices = []
    # 1) right
    if grid_index[1] < grid_size-1:
        surrounding_indices.insert(0, (grid_index[0], grid_index[1]+1))
    # 2) bottom
    if grid_index[0] < grid_size-1:
        surrounding_indices.insert(0, (grid_index[0]+1, grid_index[1]))
    # 3) left
    if grid_index[1] > 0:
        surrounding_indices.insert(0, (grid_index[0], grid_index[1]-1))
    # 4) top
    if grid_index[0] > 0:
        surrounding_indices.insert(0, (grid_index[0]-1, grid_index[1]))

    # validate existing connections, any existing must be connected to this id
    valid = True
    open_spots = []
    ids_already_connected = set()
    for index in surrounding_indices:
        if grid[index[0]][index[1]] is not None:
            if grid[index[0]][index[1]] not in wiring_map[id]:
                valid = False
                break
            else:
                ids_already_connected.add(grid[index[0]][index[1]])
        else:
            open_spots.append(index)


    # if any of the connections already there aren't valid, then remove this
    # id from the grid and backtrack up
    if not valid:
        grid[grid_index[0]][grid_index[1]] = None
        return False

    # also check if the number of open spots matches the nunmber of connections that
    ids_to_connect = wiring_map[id].difference(ids_already_connected)
    if len(ids_to_connect) != len(open_spots):
        grid[grid_index[0]][grid_index[1]] = None
        return False

    # if there is nothing left to connect, just bail out early
    if len(ids_to_connect) == 0:
        return True

    # major fuckup:
    # if because things depend on eachother, a sub connection may finish the
    # parent connection func call and cause all sorts of wierd shit
    # thank you mr egg, shout out, you the goat

    # if existing connections are valid we know this placement is okay
    # now try to place a new connection
    already_placed = []
    while len(ids_to_connect) > 0:
        print_grid_progress()
        # print_grid()
        # print('=' * 45)
        new_id = ids_to_connect.pop()
        added = False
        for index in open_spots:
            # try to add to the grid
            # if successful move onto placing the next id
            if add_to_grid(new_id, index):
                open_spots.remove(index)
                already_placed.append(index)
                added = True
                break
            # if not successful
            else:
                # try to place in the next index
                continue
        if not added:
            grid[grid_index[0]][grid_index[1]] = None
            # clear out anything already placed that is invalid too
            for spot in already_placed:
                grid[spot[0]][spot[1]] = None
            return False

    return True



# start with a corner at 0,0 (top left)
add_to_grid(starting_id, (0, 0))
print_grid()
