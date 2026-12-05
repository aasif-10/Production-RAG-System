from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from langsmith import traceable
from dotenv import load_dotenv

load_dotenv()

os.environ["LANGSMITH_TRACING"] = "TRUE"


@traceable(name="demo_basic_tracing", project_name="langsmith_demo")
def demo_basic_tracing():
    """
    Demonstrates basic tracing with LangSmith.
    """

    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.5)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant that explains concepts clearly in a simple and easy-to-understand manner.",
            ),
            ("user", "Explain {topic}"),
        ]
    )

    chain = prompt | llm | StrOutputParser()

    result = chain.invoke({"topic": "quantum computing"})

    print(f"Result: {result}")


if __name__ == "__main__":
    demo_basic_tracing()
