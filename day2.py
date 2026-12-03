from helpers import read_input_file, write_answer

program = read_input_file('day2.txt').rstrip('\n')
waypoint_order = 'roygbv' # Generalizing just in case we change the order of the rainbow or invent a new color

# Construct the waypoints object from the waypoint order (r: 0, o: 1, y: 2, etc.)
waypoints = {}
for i,j in zip(list(waypoint_order), range(len(waypoint_order))):
    waypoints[i] = j

# Get the distance from current position to the target destination (denoted by the instruction)
def get_distance(instruction, current_position):
    if waypoints[instruction] == current_position:
        distance = len(waypoints)
    elif waypoints[instruction] > current_position:
        distance = waypoints[instruction] - current_position
    else:
        distance = len(waypoints) - current_position + waypoints[instruction]
    return distance

# Rearrange the program such that each next step is the highest possible distance
def rearrange_program(program):
    # Construct an instruction count object and initialize all counts to 0
    instruction_count = {}
    for i in waypoint_order:
        instruction_count[i] = 0

    # Count all the instructions in the program
    for instruction in program:
        instruction_count[instruction] += 1

    final_program = ''
    current_position = 0
    for instruction in program:
        highest_distance = 0
        next_instruction = instruction
        # Iterate through all valid instructions to find the highest available
        for i in waypoint_order:
            current_distance = 0
            # Check if the current instruction is available, if yes, calculate the distance
            if instruction_count[i] != 0:
                current_distance = get_distance(i, current_position)
            # Check if previously calculated distance is higher than the current highest
            if current_distance > highest_distance:
                highest_distance = current_distance
                next_instruction = i
        instruction_count[next_instruction] -= 1
        current_position = waypoints[next_instruction]
        final_program += next_instruction
    return final_program

# Get the total distance traveled from the given program
def calculate_total_distance(program):
    distance = 0
    current_position = 0
    for instruction in program:
        distance += get_distance(instruction, current_position)
        current_position = waypoints[instruction]
    return distance


# Part 1 - Calculate total distance traveled from the given program
regular_distance = calculate_total_distance(program)

# Part 2 - Rearrange the program such that each next step is the highest possible distance traveled and then calculate the total distance traveled
rearranged_program = rearrange_program(program)
rearranged_distance = calculate_total_distance(rearranged_program)

write_answer('day2.txt', regular_distance)
write_answer('day2_part2.txt', rearranged_distance)
