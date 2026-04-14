"""MCP Server for Document Management with Ollama Integration."""

from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("DocumentMCP", log_level="INFO")

# Document store
DOCUMENTS = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool(description="Get list of all available document IDs")
def list_documents() -> list[str]:
    """Return a list of all available document IDs."""
    return list(DOCUMENTS.keys())


@mcp.tool(description="Read the contents of a document by ID")
def read_document(doc_id: str) -> str:
    """Read the contents of a document.

    Args:
        doc_id: The ID of the document to read (e.g., 'report.pdf', 'plan.md')

    Returns:
        The complete content of the document as a string
    """
    if doc_id not in DOCUMENTS:
        available = ", ".join(DOCUMENTS.keys())
        raise ValueError(f"Document '{doc_id}' not found. Available: {available}")

    return DOCUMENTS[doc_id]


@mcp.tool(description="Edit a document by replacing text")
def edit_document(doc_id: str, old_str: str, new_str: str) -> str:
    """Edit a document by replacing text.

    Args:
        doc_id: The ID of the document to edit (e.g., 'report.pdf')
        old_str: The exact text to find and replace
        new_str: The new text to insert in place of the old text

    Returns:
        The updated document content
    """
    if doc_id not in DOCUMENTS:
        available = ", ".join(DOCUMENTS.keys())
        raise ValueError(f"Document '{doc_id}' not found. Available: {available}")

    if old_str not in DOCUMENTS[doc_id]:
        raise ValueError(f"Text '{old_str}' not found in document '{doc_id}'")

    DOCUMENTS[doc_id] = DOCUMENTS[doc_id].replace(old_str, new_str)
    return DOCUMENTS[doc_id]


# TODO: Add MCP resource to expose all document IDs → mcp.resource("docs://documents")
# TODO: Add MCP resource to expose individual document content → mcp.resource("docs://documents/{doc_id}")
# TODO: Add MCP prompt to rewrite a document in clean markdown format
# TODO: Add MCP prompt to generate a concise summary of a document


if __name__ == "__main__":
    try:
        mcp.run(transport="stdio")
    except Exception as e:
        import sys
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
