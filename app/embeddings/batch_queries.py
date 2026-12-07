from .basic_embedding import build_rag_chain, create_vector_store


def batch_queries():
    vector_store = create_vector_store()
    rag_chain = build_rag_chain(vector_store)

    queries = [
        "What is Artificial Intelligence?",
        "How does a typical machine learning workflow start?",
        "What are the four evaluation metrics mentioned for classification tasks, and what do they measure?",
    ]

    # .batch() instead of .invoke()
    responses = rag_chain.batch(queries)

    for question, response in zip(queries, responses):
        print(f"Question: {question}")
        print(f"Answer: {response}\n")


if __name__ == "__main__":
    batch_queries()
