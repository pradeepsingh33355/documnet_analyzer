# AI Document Compliance (FastAPI)

This project implements an API that:
- accepts PDF/DOCX uploads,
- assesses them against English writing guidelines (grammar, clarity, readability),
- once grammer rules are assessed.LLM is called to check the guidelines(comany-specific)
- optionally produces a guideline-compliant corrected document for download.
  
# Features
Grammar correction using OpenAI
Document extraction using PyMuPDF
checks the grammer for LnguageTool server endpoint
API endpoint for document analysis


## Requirements
Python 3.8+
python-docx
pymupdf
OpenAI API key
LanguageTool

## Tech
FastAPI, PyMuPDF, python-docx, language-tool-python, textstat

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
ava -cp languagetool-server.jar org.languagetool.server.HTTPServer --port 8081(for ubuntu)
uvicorn app.main:app --reload
```

LanguageTool runs in serverless mode by default. If you want to point to a local LanguageTool server, set env:
```
LANGUAGETOOL_URL=http://localhost:8081
```

## API

### POST /upload
Multipart form: `file` (pdf/docx)

**Response**
{
    "status": "uploaded",
    "saved_as": "plotly_charts_2.docx",
    "path": "app/storage/original_file/plotly_charts_2.docx"
}
```

### POST /assess/{doc_id}
Returns compliance report:
```json
{
    "doc_id": "6",
    "overall": "Mostly Compliant",
    "issues": [
        {
            "message": "Possible spelling mistake found.",
            "offset": 609,
            "length": 7,
            "context": {
                "text": "...int in any Python web framework (Flask, FastAPI, Django, etc.) to  accept PDF or Word d...",
                "offset": 43,
                "length": 7
            },
            "rule": "MORFOLOGIK_RULE_EN_US"
        },
        {
            "message": "Possible spelling mistake found.",
            "offset": 1709,
            "length": 7,
            "context": {
                "text": "...   - Use a Python framework like Flask, FastAPI, or Django.  - Ensure efficient and sec...",
                "offset": 43,
                "length": 7
            },
            "rule": "MORFOLOGIK_RULE_EN_US"
        },
        {
            "message": "Possible spelling mistake found.",
            "offset": 1916,
            "length": 5,
            "context": {
                "text": "... Utilize NLP models such as OpenAI GPT, spaCy, or LanguageTool for guideline checking...",
                "offset": 43,
                "length": 5
            },
            "rule": "MORFOLOGIK_RULE_EN_US"
        }
    ],
    "guideline_notes": [
        "Aim for Flesch Reading Ease >= 60 (higher is easier).",
        "Keep average sentence length <= 20 words.",
        "Avoid grammar and spelling mistakes.",
        "Prefer active voice and clear phrasing (heuristic)."
    ]
}
```

### POST /correct/{doc_id}
Optional JSON body:
```json

```
Returns a corrected `.docx` file as attachment.


```
