sentence = "ai is powerful ai is useful"
words = sentence.lower().split()
pair_count = {}
for i in range(len(words) - 1):
    pair = (words[i], words[i + 1])
    pair_count[pair] = pair_count.get(pair, 0) + 1
print(pair_count)