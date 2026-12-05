from helpers import read_input_file, write_answer
import math

button_list = read_input_file('day5.txt').rstrip('\n').split(' ')

# Parse the button input to find the new display value
def parse_button(old_value, button):
    # Convert decimal to oct
    if 'oct' in button:
        new_value = oct(old_value)[2:]
        if len(new_value) <= 4:
            return int(new_value)
        else:
            return old_value
    # Remove the last digit (effectively the same as dividing by 10 and rounding down)
    if 'bksp' in button:
        if len(str(old_value)) == 1:
            return 0
        else:
            return math.floor(old_value/10)
    # Replace all instances of a digit with another digit
    if '->' in button:
        digit_a = button[1]
        digit_b = button[4]
        new_value = str(old_value).replace(digit_a, digit_b)
        return int(new_value)
    # Divide the display value
    if '/' in button:
        divide_value = int(button[2:len(button)-1])
        return math.floor(old_value/divide_value)
    # Multiply the display value
    if '*' in button:
        mult_value = int(button[2:len(button)-1])
        new_value = old_value*mult_value
        if len(str(new_value)) <= 4:
            return new_value
        else:
            return old_value

    # If all else fails, add new digit to the end
    new_value = str(old_value) + button[1]
    if len(new_value) <= 4:
        return int(new_value)
    else:
        return old_value

all_possible_values = {0}
three_button_values = set()
done = False
iteration = 0
new_additions = all_possible_values

# Iterate until there are no more changes
while not done:
    iteration += 1
    new_values = set()

    # Iterate through list of values added in the previous iteration to find new values after 1 button press
    for value in new_additions:
        for button in button_list:
            new_value = parse_button(value, button)
            if new_value not in all_possible_values:
                new_values.add(new_value)

    all_possible_values.update(new_values)

    # Only count the first 3 iterations (3 button presses) for part 1
    if iteration <= 3:
        three_button_values.update(new_values)
    # If there are no new values added, there are no more possible outcomes, we can stop
    if len(new_values) == 0:
        done = True

    # Set new additions to values find in the current iteration to iterate through for the next iteration
    new_additions = new_values

# Part 1 - Get the sum of all unique values after only 3 button presses
total_three_button_value = 0
for value in three_button_values:
    total_three_button_value += value

# Part 2 - Get the sum of all unique values after any number of button presses
total_value = 0
for value in all_possible_values:
    total_value += value

write_answer('day5.txt', total_three_button_value)
write_answer('day5_part2.txt', total_value)

