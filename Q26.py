def sorted_squares(nums):
    n = len(nums)
    res = [0] * n
    left = 0
    right = n - 1
    pos = n - 1

    while left <= right:
        left_sq = nums[left] * nums[left]
        right_sq = nums[right] * nums[right]
        if left_sq > right_sq:
            res[pos] = left_sq
            left = left + 1
        else:
            res[pos] = right_sq
            right = right - 1
        pos = pos - 1

    return res


print(sorted_squares([-4, -1, 0, 3, 10]))
print(sorted_squares([-7, -3, 2, 3, 11]))
print(sorted_squares([-5, -3, -1]))
print(sorted_squares([0, 2, 4]))
print(sorted_squares([-5]))
