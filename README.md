# Natural Language Processing: AI in Moroccan Education

A Python natural language processing (NLP) pipeline built as a university coursework project to collect, clean, split by language, tokenize, and analyze word frequencies from Moroccan newspaper coverage of artificial intelligence in education.

## Overview
This project processes a curated corpus of "10 articles from Moroccan newspapers" discussing the role and impact of AI in education in Morocco. The pipeline demonstrates core NLP preprocessing and exploratory text analysis steps across English and French texts.

## Repository Structure

### Scripts (Pipeline Order)
- `extract_from_links.py` — Extracts raw article text from source links.
- `language_split.py` — Separates the corpus by language (English and French).
- `clean_corpus.py` — Cleans and normalizes the text for analysis.
- `tokenize.py` — Splits the cleaned corpus into individual tokens (words).
- `word_frequency.py` — Calculates word frequencies across the tokenized corpus.

### Data & Outputs
- `aicorpus.json` — The initial/combined article corpus.
- `english_articles.json` — Extracted English-language articles.
- `french_articles.json` — Extracted French-language articles.
- `tokenized_corpus.json` — The corpus after tokenization.
- `global_word_frequency.json` — Final word frequency counts across the dataset.

## How to Run
Run the Python scripts in the following order:

```bash
python extract_from_links.py
python language_split.py
python clean_corpus.py
python tokenize.py
python word_frequency.py
