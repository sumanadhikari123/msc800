import os
import json
import requests
import pdfplumber
import docx

def extract_text_from_pdf(file_path):
    """Extracts text from a PDF file."""
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text.strip()

def extract_text_from_docx(file_path):
    """Extracts text from a DOCX file."""
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs]).strip()

def analyze_cv(cv_text, api_key):
    """Sends CV text to Google Gemini (Generative Language) API for analysis."""
    prompt = f"""
You are an expert AI recruiter analyzing a candidate's CV in IT, software engineering, data analytics and computer science fields.

1. Identify and categorize the candidate's experience into fields (e.g., Software Engineering, Lecturer, Business, Finance).
2. Suggest the main two areas of the candidate's expertise and the most relevant job roles based on the experience.
3. Provide recommendations for improving the CV in three bullet points.

CV Text:
{cv_text}
"""

    endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": api_key,
    }
    body = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    resp = requests.post(endpoint, headers=headers, json=body, timeout=60)
    if resp.status_code != 200:
        return f"Gemini API error {resp.status_code}: {resp.text}"

    j = resp.json()

    # Best-effort extraction of returned text
    def parse_gemini_response(obj):
        if not isinstance(obj, dict):
            return str(obj)
        # Try typical candidate/content structure
        if "candidates" in obj and isinstance(obj["candidates"], list):
            texts = []
            for c in obj["candidates"]:
                if isinstance(c, dict):
                    # try common keys
                    for key in ("content", "output", "text"):
                        if key in c:
                            val = c[key]
                            if isinstance(val, list):
                                for part in val:
                                    if isinstance(part, dict) and "text" in part:
                                        texts.append(part["text"])
                                    else:
                                        texts.append(str(part))
                            elif isinstance(val, str):
                                texts.append(val)
                            else:
                                texts.append(str(val))
                            break
            return "\n\n".join(texts) if texts else json.dumps(obj, indent=2)

        # fallback: try outputs or top-level text
        for key in ("outputs", "output", "response", "candidates"):
            if key in obj:
                return json.dumps(obj[key], indent=2)

        return json.dumps(obj, indent=2)

    return parse_gemini_response(j)

if __name__ == "__main__":
    file_path = input("Enter CV file path (PDF/DOCX): ").strip()

    if not os.path.exists(file_path):
        print("File not found!")
        exit()

    # Extract text based on file type
    if file_path.endswith(".pdf"):
        cv_text = extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        cv_text = extract_text_from_docx(file_path)
    else:
        print("Unsupported file format!")
        exit()

    print("\nAnalyzing CV with GPT-4.0...\n\n ", cv_text,"\n\n")
    analysis_result = analyze_cv(cv_text)
    
    print("\n--- CV Analysis Results ---\n")
    print(analysis_result)
