from collections import Counter
nums = [1, 1, 1, 2, 2, 3, 3, 3, 3, 4]
K = 2
freq = Counter(nums)
top_k = [num for num, count in freq.most_common(K)]
print(top_k)