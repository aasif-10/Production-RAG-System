from langchain_groq import ChatGroq


class TokenBudget:
    def __init__(self, max_tokens_per_request: int):
        self.max_tokens_per_request = max_tokens_per_request
        self.usage = {
            "total_input": 0,
            "total_output": 0,
            "requests": 0,
        }

        def estimate_tokens(self, text: str) -> int:
            # Simple token estimation based on whitespace
            return int(len(text.split()) * 1.3)

        def check_budget(self, text: str) -> tuple[bool, int]:
            tokens = self.estimate_tokens(text)
            return tokens <= self.max_tokens_per_request, tokens

        def record_usage(self, input_tokens: int, output_tokens: int):

            self.usage["total_input"] += input_tokens
            self.usage["total_output"] += output_tokens
            self.usage["requests"] += 1

        def get_stats(self) -> dict:
            return self.usage


class BudgetedLLM:
    def __init__(self, max_tokens: int = 4096):
        self.llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
        self.budget = TokenBudget(max_tokens_per_request=max_tokens)

    def invoke(self, query: str) -> str:
        within_budget, tokens = self.budget.check_budget(query, "")

        if not within_budget:
            raise ValueError(
                f"Query exceeds token budget of {self.budget.max_tokens_per_request} tokens. Estimated tokens: {tokens}"
            )

        response = self.llm.invoke(query)
        result = response.content

        output_tokens = self.budget.estimate_tokens(result)
        self.budget.record_usage(tokens, output_tokens)

        return result

    def get_stats(self) -> dict:
        return self.budget.get_stats()


def demo_budget_llm():
    budgeted_llm = BudgetedLLM(max_tokens=100)

    queries = [
        "What is the capital of France?",
        "Explain the theory of relativity in simple terms.",
        "Write a short poem about the sea.",
    ]

    for query in queries:
        try:
            response = budgeted_llm.invoke(query)
            print(f"Query: {query}\nResponse: {response}\n")
        except ValueError as e:
            print(f"Query: {query}\nError: {e}\n")

    stats = budgeted_llm.get_stats()
    print(f"Token usage stats: {stats}")
