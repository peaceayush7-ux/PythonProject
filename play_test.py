def all_unique_chars(s):
    freq = {}
    store = []
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    for char in s:
        if freq[char] == 1:
            store.append(char)
    return store 
    
print(all_unique_chars("ayush"))

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return seen,result

print(remove_duplicates([1,2,2,3,4,4,5]))