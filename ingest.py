from vectorstore import VectorStore
from ingest import load_pdf
from chunker import chunk_text
from pypdf import PdfReader
import re


def load_pdf(path):
    reader = PdfReader(path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text


def load_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
    


def clean_text(text):
    # Remove multiple newlines and tabs
    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    return text