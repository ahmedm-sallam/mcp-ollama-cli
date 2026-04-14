"""LLM client for interacting with Ollama/Mistral models."""

from typing import Any, Optional
from openai import OpenAI


class CompletionResponse:
    """Wrapper to adapt OpenAI SDK responses to expected interface."""

    def __init__(self, openai_response: Any) -> None:
        """Initialize response wrapper.

        Args:
            openai_response: Response object from OpenAI SDK.
        """
        self.openai_response = openai_response
        self.content = [
            {
                "type": "text",
                "text": openai_response.choices[0].message.content,
            }
        ]
        # Ollama/Mistral doesn't support tool_use
        self.stop_reason = "end_turn"

    @property
    def finish_reason(self) -> str:
        """Get the finish reason from OpenAI response."""
        return self.openai_response.choices[0].finish_reason


class LLMClient:
    """Client for interacting with local Ollama models via OpenAI SDK."""

    def __init__(self, model: str, base_url: str = "http://localhost:11434/v1") -> None:
        """Initialize LLM client.

        Args:
            model: Model name (e.g., 'mistral').
            base_url: Base URL for Ollama API. Defaults to localhost:11434.
        """
        self.client = OpenAI(api_key="ollama", base_url=base_url)
        self.model = model

    def add_user_message(self, messages: list[dict[str, str]], message: Any) -> None:
        """Add a user message to the message history.

        Args:
            messages: List of message dictionaries.
            message: Message content (string, dict, or other).
        """
        if isinstance(message, dict):
            content = message.get("content", "")
        else:
            content = str(message)

        user_message = {"role": "user", "content": content}
        messages.append(user_message)

    def add_assistant_message(
        self, messages: list[dict[str, str]], message: Any
    ) -> None:
        """Add an assistant message to the message history.

        Args:
            messages: List of message dictionaries.
            message: Message content (string, dict, or other).
        """
        if isinstance(message, str):
            content = message
        elif isinstance(message, dict):
            content = message.get("content", "")
        else:
            content = str(message)

        assistant_message = {"role": "assistant", "content": content}
        messages.append(assistant_message)

    def extract_text(self, response: CompletionResponse) -> str:
        """Extract text content from a completion response.

        Args:
            response: Response from chat completion.

        Returns:
            Extracted text content.
        """
        if isinstance(response, CompletionResponse):
            return response.openai_response.choices[0].message.content
        return response.choices[0].message.content

    def chat(
        self,
        messages: list[dict[str, str]],
        system: Optional[str] = None,
        temperature: float = 1.0,
        stop_sequences: Optional[list[str]] = None,
        tools: Optional[Any] = None,
        thinking: bool = False,
        thinking_budget: int = 1024,
    ) -> CompletionResponse:
        """Send a chat message and get a response.

        Args:
            messages: List of message dictionaries with 'role' and 'content'.
            system: System prompt.
            temperature: Sampling temperature (0.0 to 2.0).
            stop_sequences: Stop sequences (not supported by Ollama/Mistral).
            tools: Tools/functions (not supported by Ollama/Mistral).
            thinking: Enable thinking mode (not supported by Ollama/Mistral).
            thinking_budget: Thinking token budget (not supported by Ollama/Mistral).

        Returns:
            CompletionResponse with model's response.

        Note:
            Ollama/Mistral doesn't support tools, thinking, or stop_sequences.
            These parameters are accepted for API compatibility but ignored.
        """
        # Prepare messages with system prompt
        chat_messages = messages.copy()

        if system:
            chat_messages.insert(0, {"role": "system", "content": system})

        params = {
            "model": self.model,
            "max_tokens": 8000,
            "messages": chat_messages,
            "temperature": temperature,
        }

        response = self.client.chat.completions.create(**params)
        return CompletionResponse(response)


# Backward compatibility alias
Claude = LLMClient
