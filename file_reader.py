from readers.text_reader import read_text
from readers.pdf_reader import read_pdf

# Determines document type and routes to appropriate reader
def read_document(path):
    if path.endswith(".pdf"):
        return read_pdf(path)
    elif path.endswith(".txt"):
        return read_text(path)
    else:
        raise ValueError("Unsupported file format")