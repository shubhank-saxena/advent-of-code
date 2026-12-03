num_occurrences = {}

with open("input_q1.txt", "r", encoding="utf-8") as file:
    for line in file:
        num_occurrences[line.rstrip()] = num_occurrences.get(line.rstrip(), 0) + 1

desc_occurances_num = dict(sorted(num_occurrences.items(), key=lambda item: item[1], reverse=True))

most_common_numbers = list(desc_occurances_num.keys())[:3]
product = int(most_common_numbers[0]) * int(most_common_numbers[1]) * int(most_common_numbers[2])

print(product)
