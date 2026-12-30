from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()


# Read, split and store the handbook (only once, then remember it)
@st.cache_resource
def prepare_handbook():
    text = Path("handbook.txt").read_text()
    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=0)
    chunks = splitter.split_text(text)
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
    return Chroma.from_texts(chunks, embeddings)


# Ask Gemini to answer using only the chunks we found
def answer_question(question, results):
    context = "\n\n".join(result.page_content for result in results)
    prompt = f"""Answer the question using only the context below.
The question may use different words from the context, so match by meaning, not by exact words.
If the answer is not in the context, say "I don't know. Otherwise, answer in one short, friendly sentence and do not mention the context."

Context:
{context}

Question: {question}"""
    main_model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_retries=1)
    backup_model = ChatGoogleGenerativeAI(model="gemini-3.8-flash", max_retries=1)
    llm = main_model.with_fallbacks([backup_model])
    return llm.invoke(prompt).text


# The web page
st.title("Bluebird Handbook Assistant")
question = st.text_input("Ask a question about the handbook", key="question")


def use_sample(sample):
    st.session_state.question = sample


st.caption("New here? Click a sample question:")
samples = [
    "How many holidays do I get?",
    "Who pays for my hotel?",
    "Can I work from home?",
    "What is the office wifi password?",
]
with st.container(horizontal=True):
    for sample in samples:
        st.button(sample, on_click=use_sample, args=[sample])

if question:
    with st.spinner("Reading the handbook..."):
        store = prepare_handbook()
        results = store.similarity_search(question, k=2)
        answer = answer_question(question, results)
    st.write(answer)
    with st.expander("Handbook sections used"):
        for result in results:
            st.text(result.page_content)
            st.divider()