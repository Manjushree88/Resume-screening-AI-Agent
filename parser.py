import os
import re
from PyPDF2 import PdfReader
from docx import Document

# List of skills to search in resumes
SKILLS = [
    "python",
    "java",
    "sql",
    "flask",
    "django",
    "machine learning",
    "html",
    "css",
    "javascript",
    "git",
    "rest api",
    "aws",
    "excel",
    "power bi"
]


# -----------------------------
# Read Resume File
# -----------------------------
def extract_text(file_path):

    ext = os.path.splitext(file_path)[1].lower()

    text = ""

    if ext == ".pdf":
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    elif ext == ".docx":
        doc = Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"

    elif ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    else:
        raise ValueError("Unsupported file format")

    return text


# -----------------------------
# Extract Skills
# -----------------------------
def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS:
        if skill.lower() in text:
            found.append(skill)

    return found


# -----------------------------
# Extract Education
# -----------------------------
def extract_education(text):

    text = text.lower()

    education_list = [
        "b.e",
        "b.tech",
        "bachelor",
        "m.tech",
        "master",
        "computer science",
        "information science",
        "artificial intelligence"
    ]

    for edu in education_list:
        if edu in text:
            return edu.title()

    return "Not Found"


# -----------------------------
# Extract Experience
# -----------------------------
def extract_experience(text):

    text = text.lower()

    match = re.search(r'(\d+)\s+year', text)

    if match:
        return int(match.group(1))

    return 0