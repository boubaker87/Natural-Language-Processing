import re
import json
import textwrap

with open("aicorpus.json", "r", encoding="utf-8") as f:
    raw = f.read()

raw = raw.replace("“", '"').replace("”", '"')
raw = raw.replace("‘", "'").replace("’", "'")
raw = raw.replace("‑", "-")
raw = raw.replace("–", "-").replace("—", "-")

raw = re.sub(r"[\x00-\x1f\x7f]", " ", raw)

# ⭐ ADD THIS PART — split text every 80 characters
raw = "\n".join(textwrap.wrap(raw, width=80))

clean_json = {"corpus": raw.strip()}

with open("aicorpus_clean.json", "w", encoding="utf-8") as f:
    json.dump(clean_json, f, ensure_ascii=False, indent=2)

print("CLEANING COMPLETE — file saved as aicorpus_clean.json")

