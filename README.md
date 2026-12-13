
# SimplyFI – RAG-Based College FAQ Chatbot

## 1. Project Overview

SimplyFI College FAQ Chatbot is a Retrieval-Augmented Generation (RAG) application that answers college-related questions using information from a provided FAQ dataset.

The application retrieves relevant information from the dataset using semantic search and generates answers through a Large Language Model (LLM).

The chatbot is designed to answer strictly from retrieved dataset information and return a predefined fallback response when the requested information is unavailable.

## 2. Features

- Load and preprocess a CSV FAQ dataset.
- Generate text embeddings using Sentence Transformers.
- Perform semantic similarity search using FAISS.
- Retrieve the top 3 relevant FAQ records.
- Generate context-based answers using Groq.
- Prevent unsupported answers through grounding instructions.
- Return a predefined fallback for unavailable information.
- Display retrieved FAQ sources and similarity scores.
- Provide an interactive Streamlit chat interface.
- Maintain conversation history during a session.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Dataset Processing | Pandas |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| LLM Provider | Groq |
| LLM Model | openai/gpt-oss-20b |
| User Interface | Streamlit |
| Environment Variables | python-dotenv |
| Version Control | Git and GitHub |

## 4. Project Structure

```text
SimplyFI-RAG-Chatbot/
│
├── data/
│   └── college_faq.csv
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   └── chatbot.py
│
├── vector_db/
│   ├── faq_index.faiss
│   └── documents.pkl
│
├── tests/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── test_report.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.10 or later, subject to library compatibility.
- Visual Studio Code or another Python IDE.
- A Groq account and API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/vengalasaketh/SimplyFI-RAG-Chatbot.git
cd SimplyFI-RAG-Chatbot
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the Groq API Key

Create a `.env` file in the project root.

Add:

```env
GROQ_API_KEY=your_groq_api_key
```

Never share or commit your API key.

## 6. Running the Application

Start the Streamlit application from the project root:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 7. RAG Architecture

The application follows this workflow:

1. Load the FAQ dataset using Pandas.
2. Clean missing and duplicate records.
3. Convert FAQ records into searchable documents.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector index.
6. Convert the user's question into an embedding.
7. Retrieve the top 3 relevant FAQ records.
8. Send the retrieved context and question to Groq.
9. Generate a grounded response.
10. Display the answer and retrieved sources in Streamlit.

## 8. Grounding and Fallback Behavior

The chatbot is instructed to:

- Use only the retrieved dataset context.
- Avoid using general knowledge.
- Never invent unsupported information.
- Return the following exact response when information is unavailable:

"I could not find this information in the provided dataset."

## 9. Sample Questions

- What are the key timelines for course enrollment?
- When can students register for their courses?
- What resources are available on campus?
- What is the weather today?

The final question is an example of an out-of-dataset question and should trigger the fallback response.

## 10. Testing and Evaluation

Testing includes:

- Factual questions.
- Paraphrased questions.
- Out-of-dataset questions.
- Retrieval relevance.
- Grounded answer generation.

Refer to `test_report.md` for test cases, expected results, actual results and evaluation status.

## 11. Security

- Store API credentials in `.env`.
- Exclude `.env` from Git commits.
- Never publish API keys or secrets.
- Keep generated credentials private.

## 12. Conclusion

The SimplyFI RAG-Based College FAQ Chatbot demonstrates how semantic retrieval and Large Language Models can be combined to build a dataset-grounded question-answering application.
