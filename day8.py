from helpers import read_input_file, write_answer
import math

password_data = read_input_file('day8.txt').splitlines()

password_seed = password_data[0].split(' ')[1]
password_start = int(password_data[1].split(' ')[2])
password_length = int(password_data[2].split(' ')[2])

# Calculate nth triangular number
def triangular_number(n):
    return (pow(n, 2) + n)//2

# Find a number whose triangular number value is smaller than the given value (inverse of triangular number rounded down)
def find_nearest_triangular_number(n):
    return math.floor((pow(8*n+1,0.5)-1)/2)

# It's complicated to explain this without a visual aid
def find_character_at_index(seed, index):
    if index < 0:
        return seed[index]

    triangular_number_index = find_nearest_triangular_number(index)
    start_index = index - triangular_number(triangular_number_index)
    start_value = triangular_number_index * 2
    next_index = start_value - start_index
    return find_character_at_index(seed, next_index-len(seed))

# Part 1 - Find the password starting at nth position
password = ''
for i in range(password_length):
    password += find_character_at_index(password_seed, password_start-len(password_seed)-1+i)

write_answer('day8.txt', password)

# Part 2 - Find the password starting at 100000000000000 + nth position
password = ''
for i in range(password_length):
    password += find_character_at_index(password_seed, password_start+100000000000000-len(password_seed)-1+i)

write_answer('day8_part2.txt', password)

