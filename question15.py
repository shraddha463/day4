def find_pairs(nums, target):
    pairs = []

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):

            if nums[i] + nums[j] == target:
                pairs.append((nums[i], nums[j]))

    return pairs


nums = [2, 4, 3, 5, 7, 8, 9]
target = 7

print("Output Pairs:", find_pairs(nums, target))