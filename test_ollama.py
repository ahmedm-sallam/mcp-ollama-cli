import asyncio
from core.llm import LLMClient

async def test():
    # Initialize LLM client with Ollama
    llm = LLMClient(model="mistral")

    # Test a simple chat
    messages = []
    response = llm.chat(
        messages=messages,
        system="You are a helpful assistant.",
    )

    # Add test message
    messages.append({"role": "user", "content": "Say hello!"})

    # Get response
    response = llm.chat(messages=messages)
    text = llm.extract_text(response)

    print("Response from Ollama/Mistral:")
    print(text)
    print("\nOK - Ollama integration working!")

if __name__ == "__main__":
    asyncio.run(test())
