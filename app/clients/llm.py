from langchain_groq import ChatGroq


def init_llm() -> ChatGroq:
    """
    Initialize and return the Groq chat language model.

    :return: Configured ChatGroq instance.
    """
    return ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)
