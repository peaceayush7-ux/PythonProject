def most_frequent(nums):
    freq = {}
    for num in nums:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    max_count= max(freq.values())
    for num, count in freq.items():
        if count == max_count:
            return num
print(most_frequent([1,2,2,3,3,3,4,4,4,4,5,5,5,5,5]))
        