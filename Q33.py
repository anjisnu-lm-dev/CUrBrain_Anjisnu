def longest_streak(logs, max_errors):
    left = 0
    errors = 0
    best = 0

    for right in range(len(logs)):
        if logs[right] == "E":
            errors = errors + 1

        while errors > max_errors:
            if logs[left] == "E":
                errors = errors - 1
            left = left + 1

        length = right - left + 1
        if length > best:
            best = length

    return best


print(longest_streak("SSESEEES", 2))
print(longest_streak("EESSSES", 1))
print(longest_streak("EEE", 0))
print(longest_streak("SSS", 0))
print(longest_streak("ESSE", 5))