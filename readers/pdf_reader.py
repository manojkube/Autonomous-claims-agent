# Reads and extracts text from PDF documents using pdfplumber
import pdfplumber

def read_pdf(path):
    text=""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            content=page.extract_text()
            if content:
                text+=content + "\n"
    return text


