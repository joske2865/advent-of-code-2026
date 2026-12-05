from helpers import read_input_file, write_answer
import itertools
import math

barcode_list = read_input_file('day4.txt').splitlines()
barcode_order = 'roygbv' # Generalizing just in case we change the order of the rainbow or invent new colors

# Count the amount of unique color appearances excluding unknown colors
def count_unique_colors(barcode):
    return len(set([char for char in barcode if char != '?']))

# Construct a list of instructions by replacing unknowns with valid colors
def construct_instructions(barcode, length):
    instruction_list = []

    # Get a list of indexes where unknown colors appear
    unknown_positions = []
    for i in range(length):
        if barcode[i] == '?':
            unknown_positions.append(i)

    # There are base^unknown_colors possible options (base in this case is 6 (unless we reinvent the rainbow or invent new colors))
    base = len(barcode_order)
    for i in range(pow(base, len(unknown_positions))):
        new_barcode = barcode[:length]

        # For each unknown color in the barcode, replace it with one of the colors from the rainbow
        for j in range(len(unknown_positions)):
            position = unknown_positions[j]
            color_index = math.floor(i/pow(base,j)) % base # Modulo arithmetic to ensure there are no duplicates
            new_color = barcode_order[color_index]
            new_barcode = new_barcode[:position] + new_color + new_barcode[position+1:] # Replace a ? with a new color
        instruction_list.append(new_barcode)

    return instruction_list

# Test if the instructions print the correct barcode
def test_barcode(barcode, test_instructions):
    test_result = True
    for i, j in zip(barcode, itertools.cycle(test_instructions)):
        if i != j and i != '?':
            test_result = False
    return test_result

# Find the length of the instructions needed to print a barcode
def find_instruction_length(barcode):
    unique_colors = count_unique_colors(barcode)
    # Trivial cases, where every color is ? or there is only 1 color
    if unique_colors == 0 or unique_colors == 1:
        return 1

    # If there are at least 2 unique colors, the instructions must be minimum this length
    for i in range(unique_colors, len(barcode)):
        instruction_list = construct_instructions(barcode, i)
        for instruction in instruction_list:
            test_result = test_barcode(barcode, instruction)
            # If we found a set of instruction that passes the test, return the length of the current instructions
            if test_result:
                return i

    # if all else fails, return the full length of the original barcode
    return len(barcode)

# Part 1 - Find the total sum of shortest instruction sequences
total_instructions = 0
for barcode in barcode_list:
    instruction_length = find_instruction_length(barcode)
    total_instructions += instruction_length

write_answer('day4.txt', total_instructions)

# Part 2 - N/A


