# Reads plain text FNOL documents
def read_text(path):
    with open(path, "r") as f:
        return f.read()