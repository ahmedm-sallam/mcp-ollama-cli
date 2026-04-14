# mcp-ollama-cli

> A local AI chat CLI powered by Ollama and the Model Context Protocol (MCP). No API key required.

## Features

- 💬 Chat with local Ollama models (Mistral, Llama2, etc.)
- 📄 MCP document server with tools: list, read, and edit documents
- 🔗 `@mention` documents in your queries for context injection
- ⚡ `/command` prompts for document operations
- ✨ Rich CLI with autocomplete and history (prompt_toolkit)

## Architecture

```
main.py → MCPClient (stdio) → mcp_server.py
            ↓
    LLMClient (OpenAI SDK → Ollama @ localhost:11434)
```

## Prerequisites

- **Python 3.10+**
- **Ollama** installed and running ([ollama.ai](https://ollama.ai))
- **uv** (recommended) or pip

## Installation

1. Clone the repository
   ```bash
   git clone https://github.com/AhmedSallam/mcp-ollama-cli.git
   cd mcp-ollama-cli
   ```

2. Copy environment template
   ```bash
   cp .env.example .env
   # Edit .env if you want to use a different Ollama model
   ```

3. Install dependencies
   ```bash
   uv sync
   # or: pip install -e .
   ```

4. Pull Ollama model
   ```bash
   ollama pull mistral
   # or use any other model: ollama pull llama2, ollama pull neural-chat, etc.
   ```

5. Run the app
   ```bash
   uv run main.py
   ```

## Usage

### Basic Chat

```bash
uv run main.py
> hello
Response: Hello! I'm here to help...

> how are you
Response: I am a model trained...
```

### With Document Context

```bash
> @report.pdf what are the key findings?
```

The `@report.pdf` mention injects the document's content into your message, giving the LLM access to its contents.

### Available MCP Tools

| Tool | Description |
|---|---|
| `list_documents` | List all available document IDs |
| `read_document` | Read a document's content by ID |
| `edit_document` | Replace text inside a document |

## Project Structure

```
mcp-ollama-cli/
├── main.py                  # Entry point, initializes MCP client and CLI
├── mcp_server.py            # MCP document server (3 tools: list, read, edit)
├── mcp_client.py            # MCP stdio client (connects to server)
├── core/
│   ├── llm.py               # LLMClient wrapper (OpenAI SDK → Ollama)
│   ├── chat.py              # Base chat loop logic
│   ├── cli_chat.py          # CLI-specific chat with MCP integration
│   ├── cli.py               # prompt_toolkit CLI interface
│   └── tools.py             # MCP tool execution manager
├── .env                     # Configuration (gitignored)
├── .env.example             # Configuration template
├── .gitignore
├── pyproject.toml           # Project metadata and dependencies
└── uv.lock                  # Locked dependency versions
```

## Roadmap

- [ ] **MCP Resources** — Expose documents as MCP resources
- [ ] **MCP Prompts** — Add prompts to summarize/rewrite documents
- [ ] **Pytest Suite** — Proper test framework with assertions
- [ ] **Multi-Model Support** — CLI flag to select different Ollama models
- [ ] **Chat History** — Persist and load previous conversations

## Known Limitations

- Tool calling is disabled (Mistral 7B doesn't support Claude-style function calling)
- MCP prompt commands are not yet implemented (just tools)
- No persistent chat history

## License

MIT
