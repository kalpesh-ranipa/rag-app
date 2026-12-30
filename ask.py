from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
answer = llm.invoke("In one sentence, what is retrieval-augmented generation?")
print(answer.text)
