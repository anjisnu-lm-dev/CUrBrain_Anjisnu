def has_book_pair(prices, budget):
    left = 0
    right = len(prices) - 1

    while left < right:
        current_sum = prices[left] + prices[right]
        if current_sum == budget:
            return True
        elif current_sum < budget:
            left = left + 1
        else:
            right = right - 1
    return False


print(has_book_pair([5, 10, 15, 20, 25], 35))
print(has_book_pair([5, 10, 15], 30))
print(has_book_pair([10, 15, 15, 20], 30))
print(has_book_pair([5, 10, 20], 10))
print(has_book_pair([20], 20))