"""Backward compatibility module. Import from core.llm instead."""

from core.llm import LLMClient, CompletionResponse

# Backward compatibility aliases
Claude = LLMClient
OllamaResponse = CompletionResponse

__all__ = ["Claude", "LLMClient", "OllamaResponse", "CompletionResponse"]

