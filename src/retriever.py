
import faiss
import numpy as np
import pickle
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = PROJECT_ROOT / "vector_db" / "faq_index.faiss"
DOCUMENTS_PATH = PROJECT_ROOT / "vector_db" / "documents.pkl"

# Retrieval settings
TOP_K = 3
SIMILARITY_THRESHOLD = 0.35

# Load the embedding model once
print("Loading embedding model...")
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)
print("Embedding model loaded successfully!")

# Load FAISS index and documents once
def load_vector_store():
    if not INDEX_PATH.exists():
        raise FileNotFoundError(
            f"FAISS index not found: {INDEX_PATH}\n"
            "Run: python -m src.vector_store"
        )

    if not DOCUMENTS_PATH.exists():
        raise FileNotFoundError(
            f"Documents file not found: {DOCUMENTS_PATH}\n"
            "Run: python -m src.vector_store"
        )

    index = faiss.read_index(str(INDEX_PATH))

    with open(DOCUMENTS_PATH, "rb") as file:
        documents = pickle.load(file)

    if index.ntotal != len(documents):
        raise ValueError(
            "FAISS index and document count do not match."
        )

    return index, documents


# Reuse the loaded vector store for every question
faiss_index, documents = load_vector_store()


def retrieve_documents(question):
    if not question or not question.strip():
        return []

    query_embedding = embedding_model.encode(
        [question],
        normalize_embeddings=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    scores, indices = faiss_index.search(
        query_embedding,
        TOP_K
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        if score < SIMILARITY_THRESHOLD:
            continue

        results.append({
            "document": documents[idx],
            "similarity_score": float(score)
        })

    return results


if __name__ == "__main__":
    test_question = "What courses are available?"

    print(f"\nTest question: {test_question}")

    retrieved_results = retrieve_documents(test_question)

    if retrieved_results:
        for i, result in enumerate(retrieved_results, start=1):
            print(f"\nResult {i}")
            print("Similarity:", result["similarity_score"])
            print("Question:", result["document"]["question"])
            print("Answer:", result["document"]["answer"])
    else:
        print("No relevant documents found.")
