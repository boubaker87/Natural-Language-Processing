import json
from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0  # makes detection stable

with open("aicorpus_clean.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# If your JSON is {"corpus": "..."}
corpus = data["corpus"]

# Split articles by double newline
articles = [a.strip() for a in corpus.split("\n\n") if a.strip()]

arabic = []
french = []
english = []

for article in articles:
    try:
        lang = detect(article)
        print(f"Detected {lang}: {article[:40]}...")
    except:
        continue

    if lang == "ar":
        arabic.append(article)
    elif lang == "fr":
        french.append(article)
    elif lang == "en":
        english.append(article)

# Save
json.dump(arabic, open("arabic_texts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=4)
json.dump(french, open("french_texts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=4)
json.dump(english, open("english_texts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=4)

print("Done.")

