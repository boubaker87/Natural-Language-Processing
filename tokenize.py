import json

with open("aicorpus_clean.json", "r", encoding="utf-8") as f:
    data = json.load(f)

text = data["corpus"]

tokens = text.split()

print(tokens)
