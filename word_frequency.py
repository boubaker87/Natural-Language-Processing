import json
from collections import Counter

with open("aicorpus_clean.json", "r", encoding="utf-8") as f:
    data = json.load(f)

text = data["corpus"]  # this is a string

tokens = text.split()  # simple tokenization

freq = Counter(tokens)

print(freq.most_common(20))
