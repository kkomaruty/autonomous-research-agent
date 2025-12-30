from src.interfaces.claude import ClaudeInterface, Message

def test_basic_generation():
    claude = ClaudeInterface(api_key="your_key")

    messages = [
        Message(role="user", content="What is 2+2?")
    ]

    response = claude.generate(messages)

    print(f"Response: {response.content}")
    print(f"Tokens: {response.tokens_used}")
    print(f"Cost: ${claude.estimate_cost():.4f}")

    assert "4" in response.content

if __name__ == "__main__":
    test_basic_generation()