import streamlit as st
from answer import answer
from search import build_index

st.title("KIITEE 2027 Q&A")
st.caption("Unofficial student project. Confirm fees and dates on the official KIIT website.")

@st.cache_resource(show_spinner="Reading the prospectus...")
def load():
    return build_index()

model, index, chunks = load()

question = st.text_input("Ask a question about the prospectus")

if question:
    try:
        with st.spinner("Finding the answer..."):
            reply = answer(question, model, index, chunks)
        st.markdown(reply)
    except Exception:
        st.error("Something went wrong. Please try again in a minute.")