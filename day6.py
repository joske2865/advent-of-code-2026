from helpers import read_input_file, write_answer

instruction_list = read_input_file('day6.txt').splitlines()

# Construct the connections between lights based on the instructions
def construct_connections(instruction_list):
    light_connections = {}
    for instruction in instruction_list:
        lights = instruction.split('-')
        connector_light = lights[0]
        connected_lights = set(lights[1].split(','))
        if connector_light not in light_connections:
            light_connections[connector_light] = set()
        light_connections[connector_light].update(connected_lights)

        # For each connected light add the connection to its connector light to establish a 2-way connection
        for light in connected_lights:
            if light not in light_connections:
                light_connections[light] = set()
            light_connections[light].add(connector_light)

    return light_connections

# Fill the edges and corners of the grid in a spiral pattern
def fill_edges_and_corners(light_connections):
    grid = []
    grid.append([])

    corners = set([key for key in light_connections if len(light_connections[key]) == 2])
    edges = set([key for key in light_connections if len(light_connections[key]) == 3])

    previous_light = corners.pop() # Initialize first item
    done = False
    fill_index = 0
    grid[0].append(previous_light) # Fill the first light in the grid
    index = 1 # Corners are always filled in, so start at 1
    while not done:
        next_light, next_light_type = get_next_light(light_connections, previous_light, edges, corners)
        # Fill the grid edges based on the fill index in a spiral pattern
        # 0 - top row (left-right), 1 - right column (up-down), 2 - bottom row (right-left), 3 - left column (down-up)
        if fill_index == 0:
            grid[0].append(next_light)
        if fill_index == 1:
            if index >= len(grid):
                grid.append([])
                for i in range(len(grid[0])):
                    grid[index].append('0')
            grid[index][len(grid[index])-1] = next_light
        if fill_index == 2:
            grid[len(grid)-1][-index-1] = next_light
        if fill_index == 3:
            if index != len(grid)-1:
                grid[-index-1][0] = next_light

        index += 1
        if next_light_type == 'edge':
            light_connections[previous_light].discard(next_light)
            light_connections[next_light].discard(previous_light)
            edges.discard(previous_light)
        # If we reached the corner, increment fill_index to start filling another edge and revert index back to 1 (corner is already filled in)
        elif next_light_type == 'corner':
            fill_index += 1
            index = 1
            light_connections[previous_light].discard(next_light)
            light_connections[next_light].discard(previous_light)
            corners.discard(previous_light)
        else:
            done = True

        previous_light = next_light
    return grid

# Fill the middle of the grid
def fill_middle(grid, light_connections):
    rows, cols = len(grid), len(grid[0])
    for i in range(1, rows-1):
        for j in range(1, cols-1):
            # Get the light's left and up neighbours
            left, up = grid[i][j-1], grid[i-1][j]
            for light in light_connections:
                # If the light is connected to both its neighbours, fill it in
                if left in light_connections[light] and up in light_connections[light]:
                    grid[i][j] = light
                    light_connections[light].discard(up)
                    light_connections[light].discard(left)
                    light_connections[left].discard(light)
                    light_connections[up].discard(light)
                    break
    return grid

# Get the next light and its type (edge or corner)
def get_next_light(light_connections, previous_light, edges, corners):
    for edge in edges:
        if edge in light_connections[previous_light]:
            return (edge, 'edge')

    # No more edges connections means we found the next corner
    for corner in corners:
        if corner in light_connections[previous_light]:
            if len(light_connections[corner]) != 0:
                return (corner, 'corner')

    return (None, None)

# Find a specific light in the grid
def find_light(grid, light):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == light:
                return (i, j)

    return (0, 0)

# Flip the grid
def flip_grid(grid, flip_state):
    new_grid = []

    for i in range(len(grid)):
        new_grid.append([])
        for j in range(len(grid[0])):
            new_grid[i].append('0')

    if not flip_state:
        return grid
    if flip_state == 'horizontal':
        for i in range(len(grid)):
            new_grid[i] = grid[i][::-1]
    if flip_state == 'vertical':
        for i in range(len(grid)):
            new_grid[i] = grid[-i-1]

    return new_grid

# Rotate the grid
def rotate_grid(grid, rotation):
    new_grid = []

    for i in range(len(grid)):
        new_grid.append([])
        for j in range(len(grid[0])):
            new_grid[i].append('0')

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if not rotation:
                new_grid[i][j] = grid[i][j]
            if rotation == '90':
                new_grid[j][-i-1] = grid[i][j]
            if rotation == '180':
                new_grid[-i-1][-j-1] = grid[i][j]
            if rotation == '270':
                new_grid[-j-1][i] = grid[i][j]
    return new_grid

# Flip and rotate the grid to the correct orientation
def correct_grid_orientation(grid):
    rotations, flips = (None, '90', '180', '270'), (None, 'horizontal', 'vertical')

    light_coordinates = [(47, 30), (29, 59), (56, 35)]
    light_ids = ['1', '2', '3']
    new_grid = []

    for rotation in rotations:
        for flip in flips:
            new_grid = rotate_grid(grid, rotation)
            new_grid = flip_grid(new_grid, flip)
            new_light_coordinates = []
            for light in light_ids:
                new_light_coordinates.append(find_light(new_grid, light))

            # Calculate offsets from the given coordinates
            offsets = []
            for light, new_light in zip(light_coordinates, new_light_coordinates):
                offsets.append((new_light[0] - light[0], new_light[1] - light[1]))

            # Check consistency of offsets, if they're all the same, we found the right orientation of the grid
            if check_offsets(offsets):
                return (rotation, flip, offsets[0])

    return (None, None, (0, 0))

# Check that the offsets are consistent
def check_offsets(offsets):
    test_offset = offsets[0]
    for offset in offsets:
        if offset[0] != test_offset[0] or offset[1] != test_offset[1]:
            return False
    return True

# Fill the grid with the given light connection instructions
light_connections = construct_connections(instruction_list)
grid = fill_edges_and_corners(light_connections)
grid = fill_middle(grid, light_connections)

# Part 1 - Find the light in the exact middle
middle_row = len(grid) // 2
middle_col = len(grid[0]) // 2
middle_light = grid[middle_row][middle_col]

write_answer('day6.txt', middle_light)

# Part 2 - Find coordinates of the '2026' light after fixing the orientation of the grid
rotation, flip, offset = correct_grid_orientation(grid)
corrected_grid = rotate_grid(grid, rotation)
corrected_grid = flip_grid(corrected_grid, flip)
original_coordinates = find_light(corrected_grid, '2026')
fixed_coordinates = [original_coordinates[0] - offset[0], original_coordinates[1] - offset[1]]
fixed_coordinates = ','.join([str(coordinate) for coordinate in fixed_coordinates])

write_answer('day6_part2.txt', fixed_coordinates)
