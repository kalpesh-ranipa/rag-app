# Document Q&A with RAG

Ask a question in plain English and get an answer based on your own document, not on the AI model's memory.

**Status:** in progress. Steps 1 to 5 of 6 are done, and I am working on step 6, the web page.

## The problem

AI models know general facts, but they know nothing about private documents such as a company handbook. If you ask about them, the model can only guess.

**Retrieval-augmented generation (RAG)** fixes this. The app first finds the parts of the document that match the question, then gives them to the model to write the answer.

**Example:** "How many days of paid leave do I get?" The answer, 23 days, is in the sample handbook. The company is made up, so the model cannot already know it.

## How it works

```mermaid
flowchart TD
    subgraph P["Prepare the document (once)"]
        A["Document"] --> B["Split into small chunks"]
        B --> C["Turn chunks into embeddings"]
        C --> D[("Chroma vector store")]
    end
    subgraph Q["Answer a question (every time)"]
        E["User question"] --> F["Find the most similar chunks"]
        F --> G["Gemini writes an answer from those chunks"]
        G --> H["Answer"]
    end
    D --> F
```

An **embedding** is a list of numbers that represents the meaning of a text. Texts with similar meanings get similar numbers, so the app can search by meaning and not only by exact words.

## See it work

**It searches by meaning.** The question says "holidays", a word that is not in the handbook, and the search still finds the leave policy:

```text
Question: How many holidays do I get?

Leave policy
Each employee gets 23 days of paid leave per year. ...
```

**It answers from the document:**

```text
Ask a question: is there tea allowance allowed or not?
Yes, there is a tea allowance. Every employee receives 2 free boxes of tea each month.
```

**It says so when the answer is missing.** The handbook says nothing about wifi:

```text
Ask a question: What is the office wifi password?
I don't know.
```

## Progress

```mermaid
flowchart LR
    S1["1. Set up project"]:::done --> S2["2. Connect Gemini"]:::done
    S2 --> S3["3. Split document"]:::done
    S3 --> S4["4. Store and search"]:::done
    S4 --> S5["5. Answer with RAG"]:::done
    S5 --> S6["6. Web page"]:::now
    classDef done fill:#2e7d32,color:#ffffff,stroke:#1b5e20
    classDef now fill:#f9a825,color:#000000,stroke:#c17900
```

Green is done and yellow is in progress.

| Step | What it does | File | Status |
|---|---|---|---|
| 1 | Set up the project and its packages | `pyproject.toml` | Done |
| 2 | Ask Gemini a question from Python | `ask.py` | Done |
| 3 | Split the document into chunks | `split.py` | Done |
| 4 | Store the chunks and search them by meaning | `search.py` | Done |
| 5 | Answer questions using the chunks found | `rag.py` | Done |
| 6 | Build a web page with Streamlit | | In progress |

## Tools and why I chose them

| Tool | Job | Why |
|---|---|---|
| Python 3.12 and uv | Run the code and manage packages | Quick setup that others can repeat |
| LangChain | Connect the steps | Makes it easy to change the model or the store later |
| Google Gemini | Write the answers | Has a free tier and needs no large download |
| Chroma | Store and search the chunks | Runs on a laptop with no server to set up |
| Streamlit | Web page | Builds a simple page using only Python |

## Run it yourself

You need [uv](https://docs.astral.sh/uv/) and a free [Gemini API key](https://aistudio.google.com/apikey).

1. Clone this repository and open its folder in a terminal.
2. Create a file called `.env` containing `GOOGLE_API_KEY=your-key-here`.
3. Install the packages:

   ```bash
   uv sync
   ```

4. Run the parts that are ready:

   ```bash
   uv run ask.py
   uv run split.py
   uv run search.py
   uv run rag.py
   ```

The `.env` file is ignored by Git, so the key is never uploaded.

## Planned improvements

- Show which part of the document each answer came from
- Test answer quality with a small set of questions
- Support PDF files
- Add screenshots, a short demo video and a live link
