def validate_clickstream(target, stream):
    i = 0
    j = 0

    while i < len(target) and j < len(stream):
        if target[i] == stream[j]:
            i = i + 1
        j = j + 1

    return i == len(target)


print(validate_clickstream("abc", "ahbgdc"))
print(validate_clickstream("axc", "ahbgdc"))
print(validate_clickstream("acb", "ahbgdc"))
print(validate_clickstream("", "ahbgdc"))
print(validate_clickstream("abc", "ab"))