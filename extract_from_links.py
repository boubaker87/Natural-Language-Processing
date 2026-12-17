import json
from newspaper import Article

# Put your article URLs here
urls = [
    "https://telquel.ma/2025/06/03/ai-in-education-empowering-teachers-and-students-amid-challenges-in-morocco_1936046",
    "https://telquel.ma/instant-t/2026/01/30/la-strategie-ai-made-in-morocco-un-jalon-determinant-dans-la-structuration-de-lecosysteme-numerique-national-selon-seghrouchni_1973329/",
    "https://en.hespress.com/130439-a-language-with-no-alternative-higher-education-ministry-elevates-english-as-core-research-tool-in-universities.html",
    "https://en.hespress.com/108546-morocco-backs-agentic-ai-and-youth-ai-education-in-push-to-become-a-continental-leader-in-ai.html",
    "https://telquel.ma/instant-t/2026/05/12/meknes-appel-a-renforcer-leducation-aux-medias-face-a-la-desinformation-et-a-lia_1989221/",
    "https://telquel.ma/sponsors/ismail-el-karimi-linnovation-digitale-peut-faire-emerger-une-education-marocaine-plus-juste-et-de-meilleure-qualite_1981485",
    "https://lematin.ma/nation/lia-dans-les-ecoles-le-maroc-questionne-lavenir-de-son-systeme-educatif/280616",
    "https://lematin.ma/enseignement/lia-dans-lenseignement-superieur-a-laune-dun-paysage-en-mutation/272483#google_vignette",
    "https://lematin.ma/enseignement/ia-le-college-ingenierie-architecture-de-luir-et-lomsn-sallient/205042",
    "https://www.hespress.com/%d9%87%d9%88%d9%8a%d8%a9-%d8%a7%d9%84%d9%85%d8%af%d8%b1%d8%b3-%d9%81%d9%8a-%d8%b2%d9%85%d9%86-%d8%a7%d9%84%d8%b0%d9%83%d8%a7%d8%a1-%d8%a7%d9%84%d8%a7%d8%b5%d8%b7%d9%86%d8%a7%d8%b9%d9%8a-%d9%85%d9%86-1744707.html",
]

articles = []

for url in urls:
    try:
        article = Article(url)
        article.download()
        article.parse()

        articles.append({
            "url": url,
            "title": article.title,
            "text": article.text
        })

        print(f"Extracted: {url}")

    except Exception as e:
        print(f"Failed: {url} → {e}")

# Save to JSON
with open("raw_articles.json", "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=4)

print("Done. Saved to raw_articles.json")
