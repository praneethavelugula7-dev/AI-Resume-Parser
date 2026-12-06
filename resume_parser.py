import spacy
import pdfplumber
import docx
import re
import json
import sys
from pathlib import Path

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    nlp = None

SKILLS_DB = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "data science",
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",
    "spacy",
    "flask",
    "django",
    "aws",
    "azure",
    "git",
    "linux",
    "docker",
    "html",
    "css",
    "javascript",
    "scikit-learn",
    "excel",
]


def extract_text(file_name):
    text = ""
    file_path = Path(file_name)

    if file_path.suffix.lower() == ".pdf":
        with pdfplumber.open(file_name) as pdf:
            for page in pdf.pages:
                text += (page.extract_text() or "") + "\n"

    elif file_path.suffix.lower() == ".docx":
        doc = docx.Document(file_name)
        for para in doc.paragraphs:
            text += para.text + "\n"

    elif file_path.suffix.lower() == ".txt":
        text = file_path.read_text(encoding="utf-8")

    else:
        raise ValueError("Only PDF, DOCX and TXT files are supported")

    if not text.strip():
        raise ValueError("No readable text found in the resume")

    return text


def extract_basic_details(text):
    lines = text.strip().split("\n")
    name = lines[0].strip() if lines else None

    email = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    phone = re.findall(r"\+?\d[\d\s()-]{7,18}\d", text)

    return {
        "name": name,
        "email": email[0] if email else None,
        "phone": phone[0].strip() if phone else None,
    }


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def extract_experience(text):
    experience_lines = []

    start_words = [
        "experience",
        "work experience",
        "professional experience",
        "research experience",
        "employment",
        "internship",
        "teaching experience",
        "academic appointments",
    ]

    stop_words = [
        "education",
        "skills",
        "technical skills",
        "projects",
        "certifications",
        "publications",
        "achievements",
        "awards",
        "references",
    ]

    capturing = False

    for line in text.split("\n"):
        line = line.strip()

        if not line:
            continue

        heading = line.lower().strip(" :")

        if heading in start_words:
            capturing = True
            continue

        if heading in stop_words and capturing:
            capturing = False
            continue

        if capturing:
            experience_lines.append(line)

    return experience_lines


def parse_resume(file_name):
    text = extract_text(file_name)

    return {
        "basic_details": extract_basic_details(text),
        "skills": extract_skills(text),
        "experience": extract_experience(text),
    }


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python resume_parser.py <resume_file>")
        sys.exit(1)

    try:
        result = parse_resume(sys.argv[1])

        print("\n====== PARSED RESUME DATA ======\n")
        print(json.dumps(result, indent=4))

    except Exception as e:
        print("Error:", e)
        sys.exit(1)
