from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# 1. Read the handbook and split it into chunks
text = Path("handbook.txt").read_text()
splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=0)
chunks = splitter.split_text(text)

# 2. Turn the chunks into numbers and store them
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
store = Chroma.from_texts(chunks, embeddings)

# 3. Find the chunk closest in meaning to the question
question = "Who pays for my hotel?"
results = store.similarity_search(question, k=1)
print(results[0].page_content)