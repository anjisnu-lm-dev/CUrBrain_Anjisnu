def at_most(readings, limit):
    if limit < 0:
        return 0

    left = 0
    odd_count = 0
    total = 0

    for right in range(len(readings)):
        if readings[right] % 2 != 0:
            odd_count = odd_count + 1

        while odd_count > limit:
            if readings[left] % 2 != 0:
                odd_count = odd_count - 1
            left = left + 1

        total = total + (right - left + 1)

    return total


def count_exact_k(readings, k):
    return at_most(readings, k) - at_most(readings, k - 1)


print(count_exact_k([1, 1, 2, 1, 1], 3))
print(count_exact_k([2, 4, 6], 1))
print(count_exact_k([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2))
print(count_exact_k([2, 4, 1, 6], 0))
print(count_exact_k([1, 3, 5], 1))