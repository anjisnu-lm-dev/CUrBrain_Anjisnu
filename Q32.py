def max_vowels(s, k):
    vowels = "aeiou"

    count = 0
    for i in range(k):
        if s[i] in vowels:
            count = count + 1

    max_count = count

    for i in range(k, len(s)):
        if s[i] in vowels:
            count = count + 1
        if s[i - k] in vowels:
            count = count - 1
        if count > max_count:
            max_count = count

    return max_count


print(max_vowels("abciiidef", 3))
print(max_vowels("leetcode", 3))
print(max_vowels("xyz", 2))
print(max_vowels("aeiou", 5))
print(max_vowels("bcdfgaei", 3))