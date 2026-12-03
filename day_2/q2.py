base_path_direction = "roygbv"
program = ""

base_path_arrangement = {}
for index, direction in enumerate(base_path_direction):
    base_path_arrangement[direction] = index

with open("input_q1.txt", "r", encoding="utf-8") as file:
    for line in file:
        program += line.rstrip()
program = list(program)

arranged_program = []

for direction in program:
    if base_path_arrangement[direction] > base_path_arrangement["r"]:
        step_count = base_path_arrangement[direction] - base_path_arrangement["r"]

    elif base_path_arrangement[direction] <= base_path_arrangement["r"]:
        step_count = len(base_path_direction) - (base_path_arrangement["r"] - base_path_arrangement[direction])

    arranged_program.append((direction, step_count))

arranged_program = sorted(arranged_program, key=lambda x: x[1], reverse=True)

step_count = 0
current_direction = "r"
for direction, count in arranged_program:
    if base_path_arrangement[direction] > base_path_arrangement[current_direction]:
        step_count += base_path_arrangement[direction] - base_path_arrangement[current_direction]

    elif base_path_arrangement[direction] <= base_path_arrangement[current_direction]:
        step_count += len(base_path_direction) - (base_path_arrangement[current_direction] - base_path_arrangement[direction])

    current_direction = direction

print(step_count)
