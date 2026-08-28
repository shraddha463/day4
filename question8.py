numbers = [1, 3, 2, 3, 4, 1, 5, 2]

new_list = []

for num in numbers:
    if num not in new_list:
        new_list.append(num)

print(new_list)