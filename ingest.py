import os
from PyPDF2 import PdfReader

DATA_DIR = "data"

documents = []

for file in os.listdir(DATA_DIR):
    path = os.path.join(DATA_DIR, file)

    if file.endswith(".pdf"):
        reader = PdfReader(path)
        text = ""
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
        documents.append(text)

    elif file.endswith(".txt"):
        with open(path, "r", encoding="utf-8") as f:
            documents.append(f.read())

# Chunking
chunks = []
CHUNK_SIZE = 400

for doc in documents:
    for i in range(0, len(doc), CHUNK_SIZE):
        chunks.append(doc[i:i + CHUNK_SIZE])

print(f"Loaded {len(documents)} documents")
print(f"Created {len(chunks)} text chunks")
