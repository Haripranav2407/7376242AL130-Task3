sentences = [
    "Python is fun",
    "Python is powerful",
    "Fun and easy language"
]
unique_words = set()
for sentence in sentences:
    words = sentence.lower().split()
    unique_words.update(words)
print(unique_words)