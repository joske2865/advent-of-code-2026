from helpers import read_input_file, write_answer

tree_map = read_input_file('day3.txt').splitlines()

# Get all pairs of tree tiles, these will act as top corners of a square
def get_corner_pairs(tree_map):
    corner_pairs = []
    tree_tiles = []

    # Get all the coordinates where there is a tree
    for i in range(len(tree_map)):
        for j in range(len(tree_map[i])):
            if tree_map[i][j] == '#':
                tree_tiles.append((i, j))

    # Get a list of pairs of tree tiles that could potentially form a square
    for i in range(len(tree_tiles)-1):
        for j in range(i+1, len(tree_tiles)):
            # Only consider pairs if the second corner is in the same row or lower and to the right
            if tree_tiles[i][0] <= tree_tiles[j][0] and tree_tiles[i][1] < tree_tiles[j][1]:
                corner_pairs.append((tree_tiles[i], tree_tiles[j]))

    return corner_pairs

def is_square(tree_map, top_corner_pair, is_rotated):
    # Unpack the corner pair into its left and right components
    top_left, top_right = top_corner_pair

    # Calculate row and column offsets and find the coordinates of the other 2 corners of the would-be square
    offset = (top_right[0] - top_left[0], top_right[1] - top_left[1])
    bottom_left = (top_left[0] + offset[1], top_left[1] - offset[0])
    bottom_right = (top_right[0] + offset[1], top_right[1] - offset[0])

    # if any of the bottom corner coordinates are out of bounds, return false since that is not a valid corner
    if bottom_left[0] < 0 or bottom_left[0] >= len(tree_map):
        return False
    if bottom_left[1] < 0 or bottom_left[1] >= len(tree_map[0]):
        return False
    if bottom_right[0] < 0 or bottom_right[0] >= len(tree_map):
        return False
    if bottom_right[1] < 0 or bottom_right[1] >= len(tree_map[0]):
        return False

    # If bottom corners both have trees, we found a square
    if tree_map[bottom_left[0]][bottom_left[1]] == '#' and tree_map[bottom_right[0]][bottom_right[1]] == '#':
        # If we're checking for rotated squares, we found a square, if not, we must check if there is a row offset
        if is_rotated:
            return True
        else:
            if offset[0] == 0:
                return True

    return False

square_count = 0
square_count_rotated = 0
corners = get_corner_pairs(tree_map)
for corner in corners:
    # Part 1 - Count all the squares
    if is_square(tree_map, corner, False):
        square_count += 1
    # Part 2 - Count all the squares but account for rotation
    if is_square(tree_map, corner, True):
        square_count_rotated += 1

write_answer('day3.txt', square_count)
write_answer('day3_part2.txt', square_count_rotated)
