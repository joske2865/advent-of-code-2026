from helpers import read_input_file, write_answer

presents = read_input_file('day1.txt').splitlines()
present_count = {}

# Find out how many of each present there is
for present in presents:
    if present not in present_count:
        present_count[present] = 0
    present_count[present] += 1

# Sort the presents by how many of each present there is (sort by value)
sorted_presents = {}
for present_id in sorted(present_count, key=present_count.get):
    sorted_presents[present_id] = present_count[present_id]

# Convert all the present IDs to integer
present_ids = [int(key) for present_id in sorted_presents]

# Part 1 - Multiply the IDs of the 3 most occuring presents
answer = present_ids[-1] * present_ids[-2] * present_ids[-3]
write_answer('day1.txt', answer)

# Part 2 - Multiply the IDs of the 3 least occuring presents
answer = present_ids[0] * present_ids[1] * present_ids[2]
write_answer('day1_part2.txt', answer)
