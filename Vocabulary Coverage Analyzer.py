import string
expected_vocab = {"ai", "python", "data", "model", "learning"}
documents = [
    "AI and Python are powerful",
    "Data driven model",
    "Deep learning is part of AI"
]

doc_words = set()
for doc in documents:
    doc = doc.lower()
    for ch in string.punctuation:
        doc = doc.replace(ch, "")
    doc_words.update(doc.split())


matched = expected_vocab & doc_words
percentage = (len(matched) / len(expected_vocab)) * 100
print("Matched vocabulary:", matched)
print("Vocabulary coverage (%):", percentage)