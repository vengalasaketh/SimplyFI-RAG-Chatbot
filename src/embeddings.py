
import numpy as np
from sentence_transformers import SentenceTransformer

from src.data_loader import load_dataset
from src.preprocessing import prepare_documents


# Load the embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def generate_embeddings(documents):

    print("\nLoading Sentence Transformer model...")

    model = SentenceTransformer(MODEL_NAME)

    texts = [doc["text"] for doc in documents]

    print("Generating embeddings...")

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    print("\n========== EMBEDDING RESULTS ==========")
    print("Total documents:", len(documents))
    print("Embedding shape:", embeddings.shape)
    print("Vector dimensions:", embeddings.shape[1])
    print("Data type:", embeddings.dtype)
    print("First embedding sample:", embeddings[0][:5])
    print("=======================================\n")

    return model, embeddings


if __name__ == "__main__":

    df = load_dataset()

    documents = prepare_documents(df)

    model, embeddings = generate_embeddings(documents)
