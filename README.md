# AI Resume Parser

An AI-powered resume parsing application built using Python and Natural Language Processing (NLP) to extract important information from resumes.

## Features

- Extracts candidate name, email address and phone number.
- Identifies technical skills using keyword matching.
- Extracts experience details from recognized resume sections.
- Supports PDF, DOCX and TXT resume formats.
- Generates structured JSON output.

## Technologies Used

- Python
- spaCy (NLP)
- PDFPlumber
- python-docx
- Regular Expressions (Regex)
- JSON

## Project Structure

```text
AI-Resume-Parser/
│
├── resume_parser.py
├── Ai Resume.ipynb
├── AI Resume Parser.pptx
├── Project Requirement Document_Teamm.pdf
├── professional-resume-for-former-academic _DATAset.pdf
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/praneethavelugula7-dev/AI-Resume-Parser.git
```

2. Navigate to the project folder:

```bash
cd AI-Resume-Parser
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Download the spaCy English language model:

```bash
python -m spacy download en_core_web_sm
```

## Run the Project

```bash
python resume_parser.py "resume.pdf"
```

Replace `resume.pdf` with the path to your resume file.

## Output

The parser extracts candidate information, skills and experience and displays the results in JSON format.

## Future Enhancements

- OCR integration for scanned resumes.
- Improved named entity recognition.
- Resume ranking and job matching.
- Web-based interface for resume uploads.

## Author

**Praneetha Velugula**

GitHub: https://github.com/praneethavelugula7-dev
