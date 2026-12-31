# KIITEE 2027 Prospectus Q&A

**Live demo:** https://kiit-app-fb9u8uejuso5jo9ju6phce.streamlit.app

Ask questions about the KIITEE 2027-28 prospectus and get answers with page numbers.
This is an unofficial student project. Confirm fees and dates on the official KIIT website.

## How it works
1. Extract text from the PDF with pypdf and repair broken characters.
2. Split it into 150-word chunks and remove duplicates.
3. Find the 8 closest chunks using all-MiniLM-L6-v2 and FAISS.
4. Gemini answers using only those chunks.

## Results (20 test questions)
| Measure | Score |
|---|---|
| Right page found (13 answerable questions) | 13 / 13 |
| Correct answers | 19 / 20 |

## Known limitation
Fee tables lose their layout during text extraction. In testing, the app gave
the wrong B.Tech Computer Science fee even though it found the right page.

## Problems I solved
- Letters such as "ti" and "ft" were lost during text extraction.
- Repeated pages filled the search results with duplicates.

## Run it
```
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
streamlit run app.py
```
