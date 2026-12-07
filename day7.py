from helpers import read_input_file, write_answer

instruction_list = read_input_file('day7.txt').splitlines()

# Find coordinates of all locations
def find_coordinates(instruction_list):
    # Create a copy of the instruction list
    temp_instruction_list = []
    for instruction in instruction_list:
        temp_instruction_list.append(instruction)

    location_coordinates = {}
    i = 0
    done = False
    while not done:
        original_length = len(temp_instruction_list)
        while i < len(temp_instruction_list):
            unpacked_instruction = temp_instruction_list[i].split(' ')
            if unpacked_instruction[2] == 'at':
                location = unpacked_instruction[0]
                coordinates = [int(coord) for coord in unpacked_instruction[3].split(',')] # Convert to int
                if location not in location_coordinates:
                    location_coordinates[location] = coordinates
                    temp_instruction_list.pop(i) # Instruction complete, remove from the list
            if unpacked_instruction[2] == 'between':
                location = unpacked_instruction[0]
                location_a, location_b = unpacked_instruction[3], unpacked_instruction[5]

                # If both locations exist in the data, calculate the inbetween coordinates, if not, skip for now
                if location_a in location_coordinates and location_b in location_coordinates and location not in location_coordinates:
                    coordinates_a = location_coordinates[location_a]
                    coordinates_b = location_coordinates[location_b]
                    coordinates = [(coordinates_a[0]+coordinates_b[0])//2, (coordinates_a[1]+coordinates_b[1])//2]
                    location_coordinates[location] = coordinates
                    temp_instruction_list.pop(i) # Instruction complete, remove from the list
                else:
                    i += 1
            if unpacked_instruction[3] == 'from':
                offset = [int(coord) for coord in unpacked_instruction[2].split(',')] # Convert to int for calculating
                location = unpacked_instruction[0]
                original_location = unpacked_instruction[4]

                # If original location exists in the data, calculate coordinates based on the offset, if not, skip for now
                if original_location in location_coordinates and location not in location_coordinates:
                    original_coordinates = location_coordinates[original_location]
                    coordinates = [original_coordinates[0]+offset[0], original_coordinates[1]+offset[1]]
                    location_coordinates[location] = coordinates
                    temp_instruction_list.pop(i) # Instruction complete, remove from the list
                else:
                    i += 1


        # If the list hasn't changed at all in the last iteration, it means we're done, else set i back to 0 and try again
        new_length = len(temp_instruction_list)
        if new_length == original_length:
            done = True
        else:
            i = 0

    return location_coordinates


# Part 1 - Find the location of the shovel
location_coordinates = find_coordinates(instruction_list)
shovel_location = ','.join([str(coord) for coord in location_coordinates['SHOVEL']]) # Convert coordinates to str and then join them
write_answer('day7.txt', shovel_location)

# Part 2 - N/A


