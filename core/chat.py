from core.llm import LLMClient
from mcp_client import MCPClient
from core.tools import ToolManager


class Chat:
    def __init__(self, llm_service: LLMClient, clients: dict[str, MCPClient]):
        self.llm_service = llm_service
        self.clients = clients
        self.messages: list[dict] = []

    async def _process_query(self, query: str):
        self.messages.append({"role": "user", "content": query})

    async def run(
        self,
        query: str,
    ) -> str:
        await self._process_query(query)

        # Get response from Ollama/Mistral
        response = self.llm_service.chat(
            messages=self.messages,
            tools=None,  # Ollama/Mistral doesn't support tool calling
        )

        # Extract and return the text response
        # Ollama/Mistral doesn't support tool_use, so we just return the text
        final_text_response = self.llm_service.extract_text(response)

        # Add assistant's response to message history
        self.llm_service.add_assistant_message(self.messages, final_text_response)

        return final_text_response
