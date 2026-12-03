base_path_direction = "roygbv"
program = ""

with open("input_q1.txt", "r", encoding="utf-8") as file:
    for line in file:
        program += line.rstrip()
program = list(program)

base_path_arrangement = {}
for index, direction in enumerate(base_path_direction):
    base_path_arrangement[direction] = index

step_count = 0
current_marker = "r"

for direction in program:
    if base_path_arrangement[direction] > base_path_arrangement[current_marker]:
        step_count += base_path_arrangement[direction] - base_path_arrangement[current_marker]

    elif base_path_arrangement[direction] <= base_path_arrangement[current_marker]:
        step_count += len(base_path_direction) - (base_path_arrangement[current_marker] - base_path_arrangement[direction])

    current_marker = direction

print(step_count)
