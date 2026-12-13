import faiss
import numpy as np
import pickle
from pathlib import Path
from sentence_transformers import SentenceTransformer

from src.data_loader import load_dataset
from src.preprocessing import prepare_documents
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = PROJECT_ROOT / "vector_db" / "faq_index.faiss"
DOCUMENTS_PATH = PROJECT_ROOT / "vector_db" / "documents.pkl"

TOP_K = 3
SIMILARITY_THRESHOLD = 0.35

def load_or_build_vector_store():
    """
    Load the persisted FAISS index when present. On a fresh deployment,
    build it from the committed CSV dataset and save it locally.
    """
    if INDEX_PATH.exists() and DOCUMENTS_PATH.exists():
        index = faiss.read_index(str(INDEX_PATH))
        with open(DOCUMENTS_PATH, "rb") as file:
            docs = pickle.load(file)

        if index.ntotal == len(docs):
            model = SentenceTransformer(
                "sentence-transformers/all-MiniLM-L6-v2"
            )
            return model, index, docs

    print("FAISS index not found or incomplete. Building from dataset...")
    df = load_dataset()
    docs = prepare_documents(df)
    model, embeddings = generate_embeddings(docs)
    index = create_vector_store(embeddings, docs)
    return model, index, docs


print("Loading retrieval system...")
embedding_model, faiss_index, documents = load_or_build_vector_store()
print("Retrieval system ready.")


def retrieve_documents(question):
    if not question or not question.strip():
        return []

    query_embedding = embedding_model.encode(
        [question],
        normalize_embeddings=True
    )
    query_embedding = np.asarray(query_embedding, dtype=np.float32)

    scores, indices = faiss_index.search(query_embedding, TOP_K)

    results = []
    for score, idx in zip(scores[0], indices[0]):
        if idx == -1 or score < SIMILARITY_THRESHOLD:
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
