import re
import unicodedata
from itertools import product
from pathlib import Path
from pypdf import PdfReader
from wordfreq import zipf_frequency

OPTIONS = ["ti", "ft", "tt", "tf"]

def repair(match):
    parts = match.group().split("\x00")
    if len(parts) > 5:
        return "".join(parts)
    candidates = []
    for combo in product(OPTIONS, repeat=len(parts) - 1):
        word = parts[0]
        for letters, part in zip(combo, parts[1:]):
            word += letters + part
        candidates.append(word)
    return max(candidates, key=lambda w: zipf_frequency(w, "en"))

def clean(text):
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("Ɵ", "ti")
    text = re.sub(r"\S*\x00\S*", repair, text)
    return text.strip()

def load_pages(folder="data"):
    pages = []
    for pdf in Path(folder).glob("*.pdf"):
        for number, page in enumerate(PdfReader(pdf).pages, start=1):
            text = clean(page.extract_text() or "")
            if text:
                pages.append({"file": pdf.name, "page": number, "text": text})
    return pages

if __name__ == "__main__":
    pages = load_pages()
    print(len(pages), "pages with text")

    for p in pages:
        if p["page"] == 7:
            print(p["text"])