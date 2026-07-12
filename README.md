# Resume Screening AI Agent

## Project Overview

This AI Agent screens multiple resumes against a Job Description using Natural Language Processing (NLP). It extracts resume text, compares it with the job description using TF-IDF and Cosine Similarity, ranks candidates, and generates CSV and JSON reports.

---

## Features

- Supports PDF, DOCX and TXT resumes
- Reads Job Description
- Calculates similarity using TF-IDF + Cosine Similarity
- Ranks candidates
- Generates ranking.csv
- Generates ranking.json

---

## Project Structure

Resume-screening-AI-Agent/
│
├── app.py
├── parser.py
├── scorer.py
├── utils.py
├── requirements.txt
├── resumes/
├── jd/
├── output/
└── README.md

---

## Installation

pip install -r requirements.txt

---

## Run

python app.py

---

## Output

- output/ranking.csv
- output/ranking.json

---

## Scoring Method

TF-IDF Vectorization

Cosine Similarity

---

## Future Improvements

- Semantic Search
- OpenAI Embeddings
- OCR Support
- Skill Weighting
- Experience Weighting

---

## Author

Manju Shree