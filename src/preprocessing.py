
from src.data_loader import load_dataset


def prepare_documents(df):
    """Convert FAQ rows into searchable text documents."""

    documents = []

    for index, row in df.iterrows():
        question = row["question"]
        answer = row["answer"]

        document = (
            f"Question: {question}\n"
            f"Answer: {answer}"
        )

        documents.append({
            "id": index,
            "text": document,
            "question": question,
            "answer": answer
        })

    print("\n========== PREPROCESSING RESULTS ==========")
    print("Total documents created:", len(documents))

    print("\nFirst document:")
    print(documents[0]["text"])

    print("\n===========================================\n")

    return documents


if __name__ == "__main__":
    df = load_dataset()
    documents = prepare_documents(df)
