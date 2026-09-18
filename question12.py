def rotate_left(lst, k):
    k = k % len(lst)
    return lst[k:] + lst[:k]


lst = [1, 2, 3, 4, 5]
k = 2

result = rotate_left(lst, k)

print(result)