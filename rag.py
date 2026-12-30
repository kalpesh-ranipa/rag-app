from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# 1. Prepare the document
text = Path("handbook.txt").read_text()
splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=0)
chunks = splitter.split_text(text)
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
store = Chroma.from_texts(chunks, embeddings)

# 2. Find the two chunks closest in meaning to the question
question = input("Ask a question: ")
results = store.similarity_search(question, k=2)
context = "\n\n".join(result.page_content for result in results)

# 3. Ask Gemini to answer using only those chunks
prompt = f"""Answer the question using only the context below.
If the answer is not in the context, say "I don't know."

Context:
{context}

Question: {question}"""

# llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

answer = llm.invoke(prompt)
print(answer.text)