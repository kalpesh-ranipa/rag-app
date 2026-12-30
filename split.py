from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = Path("handbook.txt").read_text()

splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=0)
chunks = splitter.split_text(text)

print("Number of chunks:", len(chunks))
for chunk in chunks:
    print("-----")
    print(chunk)