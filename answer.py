from google import genai
from google.genai import types
from search import build_index, search

MODEL = "gemini-3.1-flash-lite"

client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))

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
        try:
            print(answer(question, model, index, chunks))
        except Exception as error:
            print("Error:", error)
            print("\nModels your key can use:")
            for m in client.models.list():
                print(m.name)