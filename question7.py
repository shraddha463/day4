def find_min_max(numbers):
    largest = numbers[0]
    smallest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

        if num < smallest:
            smallest = num

    return largest, smallest


numbers = [34, 12, 89, 5, 67]

maximum, minimum = find_min_max(numbers)

print("Max =", maximum)
print("Min =", minimum)