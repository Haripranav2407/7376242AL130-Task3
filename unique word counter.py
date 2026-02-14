paragraph = input()
words = paragraph.lower().split()
unique_words = set(words)
print(len(unique_words))