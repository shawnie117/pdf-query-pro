import streamlit as st
import google.generativeai as genai
import os
from PyPDF2 import PdfReader
from dotenv import load_dotenv

# Page configuration
st.set_page_config(page_title="PDF Query Pro", page_icon="📄", layout="wide")

# Custom CSS for modern UI
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def extract_text_from_pdf(pdf_files):
    text = ""
    for pdf in pdf_files:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_gemini_response(text, question):
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"""
    You are an intelligent document assistant. Use the provided context to answer the user's question accurately.
    If the answer is not in the context, say "I'm sorry, but I couldn't find information about that in the document."
    
    Context:
    {text}
    
    Question:
    {question}
    
    Answer:
    """
    response = model.generate_content(prompt)
    return response.text

def main():
    st.title("📄 PDF Query Pro")
    st.subheader("Chat with your documents using AI")

    with st.sidebar:
        st.header("Upload Center")
        pdf_docs = st.file_uploader("Upload your PDF Files", accept_multiple_files=True, type=["pdf"])
        if st.button("Process Documents"):
            if pdf_docs:
                with st.spinner("Analyzing..."):
                    raw_text = extract_text_from_pdf(pdf_docs)
                    st.session_state.raw_text = raw_text
                    st.success("Done! You can now ask questions.")
            else:
                st.error("Please upload at least one PDF.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if question := st.chat_input("Ask a question about your PDF:"):
        if "raw_text" not in st.session_state:
            st.error("Please upload and process a document first.")
        else:
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = get_gemini_response(st.session_state.raw_text, question)
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()
