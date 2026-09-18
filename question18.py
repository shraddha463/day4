a = [1, 2, [3, 4]]
b = a.copy()

b[0] = 99
b[2][0] = 77

print("a:", a)
print("b:", b)