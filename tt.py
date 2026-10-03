def char_count(s):
    freq = {}

    for char in s:
        freq[char] = freq.get(char, 0) + 1

    return freq

print(char_count("banana"))


c = 'ayush'
freq = {}
for char in c:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
print(freq)

