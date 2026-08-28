def flatten_list(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)

    return result


numbers = [1, [2, 3], [4, [5, 6]], 7]

print(flatten_list(numbers))