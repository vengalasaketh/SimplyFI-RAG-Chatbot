
from src.retriever import retrieve_documents
from src.llm import generate_answer


def ask_chatbot(question):
    retrieved_results = retrieve_documents(question)

    answer = generate_answer(
        question,
        retrieved_results
    )

    return answer, retrieved_results


if __name__ == "__main__":
    print("\nSimplyFI RAG Chatbot")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        answer, results = ask_chatbot(question)

        print("\nChatbot:", answer)

        if results:
            print("\nRetrieved Sources:")

            for i, result in enumerate(results, start=1):
                document = result["document"]

                print(f"\nSource {i}")
                print("Question:", document["question"])
                print(
                    "Similarity:",
                    round(result["similarity_score"], 4)
                )
