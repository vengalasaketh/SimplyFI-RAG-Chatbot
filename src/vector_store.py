
import faiss
import numpy as np
import pickle
from pathlib import Path

from src.data_loader import load_dataset
from src.preprocessing import prepare_documents
from src.embeddings import generate_embeddings


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INDEX_DIR = PROJECT_ROOT / "vector_db"
INDEX_PATH = INDEX_DIR / "faq_index.faiss"
DOCUMENTS_PATH = INDEX_DIR / "documents.pkl"


def create_vector_store(embeddings, documents):

    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    embeddings = np.asarray(embeddings, dtype=np.float32)

    dimension = embeddings.shape[1]

    # Initialize FAISS index
    index = faiss.IndexFlatIP(dimension)

    # Store document embeddings
    index.add(embeddings)

    # Save FAISS index
    faiss.write_index(index, str(INDEX_PATH))

    # Save corresponding documents
    with open(DOCUMENTS_PATH, "wb") as file:
        pickle.dump(documents, file)

    print("\n========== FAISS RESULTS ==========")
    print("Total vectors stored:", index.ntotal)
    print("Vector dimensions:", index.d)
    print("Index type: IndexFlatIP")
    print("FAISS index saved:", INDEX_PATH)
    print("Documents saved:", DOCUMENTS_PATH)
    print("===================================\n")

    return index


if __name__ == "__main__":

    df = load_dataset()

    documents = prepare_documents(df)

    model, embeddings = generate_embeddings(documents)

    index = create_vector_store(embeddings, documents)
