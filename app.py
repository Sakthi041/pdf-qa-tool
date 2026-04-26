import os
from dotenv import load_dotenv
import streamlit as st
from PyPDF2 import PdfReader
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY")
)

def get_pdf_text(pdf):
    text = ""
    pdf_reader = PdfReader(pdf)
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def ask_ai(context, question):
    response = client.chat.completions.create(
        model="openrouter/auto",
        messages=[
            {"role": "user", "content": f"Based on this document:\n{context[:3000]}\n\nAnswer this question:\n{question}"}
        ]
    )
    return response.choices[0].message.content

st.title("📄 AI PDF Question Answering Tool")
st.write("Upload a PDF and ask anything from it!")

pdf = st.file_uploader("Upload your PDF", type="pdf")
if pdf:
    text = get_pdf_text(pdf)
    st.success("PDF loaded! Ask your question below.")
    question = st.text_input("Ask a question:")
    if question:
        with st.spinner("Finding answer..."):
            answer = ask_ai(text, question)
            st.write("### Answer:")
            st.write(answer)