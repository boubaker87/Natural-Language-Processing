# AI in Moroccan Education — NLP Corpus Pipeline

A Python natural language processing (NLP) pipeline built as a university coursework project to collect, clean, and analyze media coverage of artificial intelligence in education in Morocco.

## Overview
This project processes a small, curated corpus of 10 articles from Moroccan newspapers discussing the role and impact of AI in Moroccan education. The pipeline handles text extraction from URLs, corpus cleaning, language splitting, tokenization, and word frequency analysis.

## Repository Structure
- `extract_from_links.py` — Extracts raw article text from source links into JSON (`raw_articles.json`).
- `clean_corpus.py` — Cleans and normalizes the extracted text (`aicorpus_clean.json`).
- `02_language_split_safe.py` — Splits the corpus by language (e.g., English, French, Arabic).
- `tokenize.py` — Tokenizes the cleaned text for analysis.
- `word_frequency.py` — Calculates word frequencies across the corpus.

## How to Run
1. Install dependencies 
2. Run the scripts in sequence:
   ```bash
   python extract_from_links.py
   python clean_corpus.py
   python 02_language_split_safe.py
   python tokenize.py
   python word_frequency.py
