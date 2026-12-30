import os
import streamlit as st
from google import genai
from google.genai import types
from search import build_index, search

MODEL = "gemini-3.1-flash-lite"

api_key = os.environ.get("GEMINI_API_KEY") or st.secrets["GEMINI_API_KEY"]
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(api_version="v1beta"),
)

def answer(question, model, index, chunks):
    found = search(question, model, index, chunks)
    context = "\n\n".join(f"[Page {c['page']}] {c['text']}" for c in found)
    prompt = f"""Answer using only the context below.
Cite page numbers. If the answer is not there, say "I don't know".
If fees differ by course, say which course each fee is for, only if the context shows it.

Context:
{context}

Question: {question}"""
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text

if __name__ == "__main__":
    model, index, chunks = build_index()
    while True:
        question = input("\nAsk a question (or type quit): ")
        if question == "quit":
            break
        print(answer(question, model, index, chunks))