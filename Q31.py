def max_average_load(loads, k):
    current_sum = 0
    for i in range(k):
        current_sum = current_sum + loads[i]

    max_sum = current_sum

    for i in range(k, len(loads)):
        current_sum = current_sum + loads[i] - loads[i - k]
        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum / k

print(max_average_load([1, 12, -5, -6, 50, 3], 4))
print(max_average_load([5, 5], 1))
print(max_average_load([-4, -2, -8, -1], 2))
print(max_average_load([10, 20, 30], 3))
print(max_average_load([3, 1, 4, 1, 5, 9, 2], 2))