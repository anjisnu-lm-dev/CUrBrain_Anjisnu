def is_valid(ch):
    return ch == 'N' or ch == 'S' or ch == 'E' or ch == 'W'


def is_return_to_base(log):
    left = 0
    right = len(log) - 1

    while left < right:
        while left < right and not is_valid(log[left]):
            left = left + 1
        while left < right and not is_valid(log[right]):
            right = right - 1

        if log[left] != log[right]:
            return False

        left = left + 1
        right = right - 1

    return True


print(is_return_to_base("N- E.. . E, -N"))
print(is_return_to_base("S - W - N"))
print(is_return_to_base("W"))
print(is_return_to_base("--- . , "))
print(is_return_to_base("N.S-E,S-N"))